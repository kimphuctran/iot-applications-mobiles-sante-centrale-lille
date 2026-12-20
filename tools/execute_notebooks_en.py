"""Execute EN companions and verify their calculations against read-only FR sources."""
from pathlib import Path
from contextlib import redirect_stdout, redirect_stderr
import ast
import base64
import hashlib
import io
import json
import math
import os
import runpy
import nbformat
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
TRANSLATOR = runpy.run_path(str(ROOT/'tools/translate_notebooks_en.py'))
TEXT = TRANSLATOR['TEXT']
BACK = {v:k for k,v in TEXT.items()}
HELPER_NAMES = {'english_output','display_english','print_english'}

class CanonicalCode(ast.NodeTransformer):
    def visit_Module(self, node):
        node.body = [x for x in node.body
                     if not (isinstance(x,ast.FunctionDef) and x.name in HELPER_NAMES)
                     and not (isinstance(x,ast.Assign) and any(
                         isinstance(t,ast.Name) and t.id=='_ENGLISH_LABELS' for t in x.targets))]
        return self.generic_visit(node)
    def visit_Name(self,node):
        if node.id=='display_english':node.id='display'
        if node.id=='print_english':node.id='print'
        return node
    def visit_Call(self,node):
        if isinstance(node.func,ast.Name) and node.func.id=='english_output':
            assert len(node.args)==1 and not node.keywords
            return self.visit(node.args[0])
        if isinstance(node.func,ast.Attribute) and node.func.attr=='text':
            for keyword in node.keywords:
                if keyword.arg=='color' and isinstance(keyword.value,ast.IfExp):
                    keyword.value=ast.Name(id='NAVY',ctx=ast.Load())
        return self.generic_visit(node)
    def visit_Constant(self,node):
        if isinstance(node.value,str):
            if node.value in BACK:node.value=BACK[node.value]
            else:
                for en,fr in BACK.items():
                    node.value=node.value.replace(en,fr)
        return node

def check_code(fr,en):
    checked=0
    assert len(fr.cells)==len(en.cells)
    for i,(a,b) in enumerate(zip(fr.cells,en.cells)):
        assert a.cell_type==b.cell_type
        if a.cell_type!='code':continue
        original=ast.dump(ast.parse(a.source),include_attributes=False)
        canonical=ast.dump(CanonicalCode().visit(ast.parse(b.source)),include_attributes=False)
        if original!=canonical:
            import difflib
            diff='\n'.join(difflib.unified_diff(
              ast.unparse(ast.parse(a.source)).splitlines(),
              ast.unparse(CanonicalCode().visit(ast.parse(b.source))).splitlines(),
              fromfile=f'FR cell {i}',tofile=f'canonical EN cell {i}'))
            raise AssertionError(diff)
        checked+=1
    return checked

def execute(nb,path,work,save_figures):
    work.mkdir(parents=True,exist_ok=True)
    ns={'__name__':'__notebook__'}
    count=0;figure_count=0;previous=Path.cwd()
    try:
        os.chdir(work)
        for cell in nb.cells:
            if cell.cell_type!='code':continue
            count+=1;cell.execution_count=count;cell.outputs=[]
            stdout,stderr=io.StringIO(),io.StringIO()
            def display(*objects):
                for obj in objects:
                    data={'text/plain':repr(obj)}
                    if hasattr(obj,'_repr_html_'):
                        html=obj._repr_html_()
                        if html:data['text/html']=html
                    cell.outputs.append(nbformat.v4.new_output('display_data',data=data,metadata={}))
            def capture_figures(*args,**kwargs):
                nonlocal figure_count
                for number in plt.get_fignums():
                    fig=plt.figure(number);figure_count+=1
                    if save_figures:
                        buffer=io.BytesIO()
                        fig.savefig(buffer,format='png',dpi=100,bbox_inches='tight')
                        payload=buffer.getvalue()
                        (work/f'figure-{figure_count:02d}.png').write_bytes(payload)
                        cell.outputs.append(nbformat.v4.new_output('display_data',metadata={},data={
                          'image/png':base64.b64encode(payload).decode('ascii'),
                          'text/plain':'Teaching figure calculated with matplotlib.'}))
                    plt.close(fig)
            ns['display']=display
            plt.show=capture_figures
            try:
                with redirect_stdout(stdout),redirect_stderr(stderr):
                    exec(compile(cell.source,f'{path.name}:cell-{count}','exec'),ns)
                    capture_figures()
            finally:
                for name,stream in [('stdout',stdout),('stderr',stderr)]:
                    if stream.getvalue():
                        cell.outputs.append(nbformat.v4.new_output('stream',name=name,text=stream.getvalue()))
    finally:
        os.chdir(previous)
        plt.close('all')
    return ns,figure_count

def label(x):
    return BACK.get(x,x) if isinstance(x,str) else x

def numeric_view(obj):
    """Keep every numerical value and shape, normalising only translated labels."""
    if isinstance(obj,pd.DataFrame):
        return {'frame_shape':obj.shape,'index':[label(x) for x in obj.index],
                'columns':[label(x) for x in obj.columns],
                'values':numeric_view(obj.to_numpy())}
    if isinstance(obj,pd.Series):
        return {'series_index':[label(x) for x in obj.index],
                'values':numeric_view(obj.to_numpy())}
    if isinstance(obj,np.ndarray):
        return {'array_shape':obj.shape,'values':numeric_view(obj.tolist())}
    if isinstance(obj,dict):
        return {label(k):numeric_view(v) for k,v in obj.items()}
    if isinstance(obj,(list,tuple)):
        return [numeric_view(v) for v in obj]
    if isinstance(obj,np.generic):
        return numeric_view(obj.item())
    if isinstance(obj,float) and math.isnan(obj):return '<NaN>'
    if isinstance(obj,(int,float,bool)) or obj is None:return obj
    if isinstance(obj,str):return label(obj)
    raise TypeError(type(obj))

VARIABLES={
 1:['bilan','reference','t','packet_id','lost_packets','present','signal','received','extrait','comparaison'],
 2:['X','y','groups','train_window','test_window','train_group','test_group',
    'scores_fenetres','scores_personnes','bilan_fenetres','bilan_personnes',
    'comparaison','cm','observed','announced','vpp','prevalences'],
 3:['parametres','limites','bilan','resultats','table','matrix','actions','vide'],
 4:['centres','table','ponderee','egale','table_sans_c','ponderee_sans_c','vide',
    't','signal','observation','controle','provenance'],
 5:['parametres','base','variante','comparaison','couts','file_base','file_variante'],
}
report=[]
for original in sorted((ROOT/'notebooks').glob('*.ipynb')):
    n=int(original.name[:2]);dest=ROOT/'notebooks/en'/original.name
    digest=hashlib.sha256(original.read_bytes()).hexdigest()
    fr=nbformat.read(original,as_version=4)
    en=nbformat.read(dest,as_version=4)
    checked=check_code(fr,en)
    ns_fr,_=execute(fr,original,ROOT/'.validation/en_reference'/original.stem,False)
    ns_en,figures=execute(en,dest,ROOT/'.validation/en'/original.stem,True)
    for name in VARIABLES[n]:
        assert numeric_view(ns_fr[name])==numeric_view(ns_en[name]),f'{dest.name}: {name} differs'
    assert hashlib.sha256(original.read_bytes()).hexdigest()==digest, 'French source changed during validation'
    nbformat.validate(en)
    nbformat.write(en,dest)
    entry={'notebook':str(dest.relative_to(ROOT)),'cells':len(en.cells),
           'code_cells':checked,'figures':figures,'errors':0,
           'calculation_ast_identical':True,
           'matching_result_objects':VARIABLES[n],
           'french_source_unchanged':True,
           'execution_method':'Direct Python; standard cells; no kernel socket'}
    report.append(entry)
    print(json.dumps(entry),flush=True)
(ROOT/'.validation/notebook_execution_en.json').write_text(json.dumps(report,indent=2)+'\n')
print(f'PASS: {len(report)} notebooks, {sum(x["code_cells"] for x in report)} code cells, '
      f'{sum(x["figures"] for x in report)} figures; calculations and numerical results preserved.')


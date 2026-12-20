"""Execute ordinary Python notebook cells locally, without a network kernel.

This course uses no IPython magics. The executor captures display(), text and
matplotlib figures. It validates nbformat and leaves standard Colab notebooks.
"""
from pathlib import Path
from contextlib import redirect_stdout, redirect_stderr
import base64
import io
import json
import os
import nbformat
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
index=json.loads((ROOT/'data/module_index.json').read_text())
report=[]
for module in index['modules']:
    path=ROOT/module['notebook']
    notebook=nbformat.read(path,as_version=4)
    work=ROOT/'.validation'/path.stem
    work.mkdir(parents=True,exist_ok=True)
    namespace={'__name__':'__notebook__'}
    count=0
    previous=Path.cwd()
    try:
        os.chdir(work)
        for cell in notebook.cells:
            if cell.cell_type!='code':continue
            count+=1;cell.execution_count=count;cell.outputs=[]
            stdout,stderr=io.StringIO(),io.StringIO()
            def display(*objects):
                for obj in objects:
                    data={'text/plain':repr(obj)}
                    if hasattr(obj,'_repr_html_'):
                        rendered=obj._repr_html_()
                        if rendered:data['text/html']=rendered
                    cell.outputs.append(nbformat.v4.new_output('display_data',data=data,metadata={}))
            def capture_figures(*args,**kwargs):
                for number in plt.get_fignums():
                    fig=plt.figure(number);buffer=io.BytesIO()
                    fig.savefig(buffer,format='png',dpi=100,bbox_inches='tight')
                    cell.outputs.append(nbformat.v4.new_output('display_data',metadata={},data={
                        'image/png':base64.b64encode(buffer.getvalue()).decode('ascii'),
                        'text/plain':'Figure pédagogique calculée avec matplotlib.'}))
                    plt.close(fig)
            namespace['display']=display
            plt.show=capture_figures
            try:
                with redirect_stdout(stdout),redirect_stderr(stderr):
                    exec(compile(cell.source,f'{path.name}:cell-{count}','exec'),namespace)
                    capture_figures()
            finally:
                for name,stream in [('stdout',stdout),('stderr',stderr)]:
                    if stream.getvalue():cell.outputs.append(nbformat.v4.new_output('stream',name=name,text=stream.getvalue()))
    finally:
        os.chdir(previous)
    nbformat.validate(notebook)
    nbformat.write(notebook,path)
    errors=[o for c in notebook.cells if c.cell_type=='code' for o in c.get('outputs',[]) if o.output_type=='error']
    entry={'notebook':module['notebook'],'cells':len(notebook.cells),
           'code_cells':sum(c.cell_type=='code' for c in notebook.cells),
           'figures':sum('image/png' in o.get('data',{}) for c in notebook.cells if c.cell_type=='code' for o in c.get('outputs',[])),
           'errors':len(errors),'execution_method':'Direct Python; standard cells; no kernel socket'}
    assert not errors
    report.append(entry);print(json.dumps(entry),flush=True)
(ROOT/'.validation/notebook_execution.json').write_text(json.dumps(report,indent=2)+'\n')

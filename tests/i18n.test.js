import test from 'node:test';
import assert from 'node:assert/strict';
import {readFile} from 'node:fs/promises';
import {EN,PAGE,METHODS_EN,setLanguage,t} from '../assets/i18n.js';
import {FIELDS,PROMPTS,STAGES} from '../assets/content.js';

const root=new URL('../',import.meta.url);
const readJSON=async path=>JSON.parse(await readFile(new URL(path,root),'utf8'));
const placeholders=s=>[...s.matchAll(/\{([a-zA-Z_]+)\}/g)].map(m=>m[1]).sort();

test('all parameter/help text and translated templates retain their symbols',()=>{
 const neutral=new Set(['','Hz','min','%','mAh','ms','ppm','s','ratio','€','€/h']);
 for(const field of Object.values(FIELDS).flatMap(f=>[...f.basic,...f.advanced])){
  for(const s of [field.label,field.help,field.unit,...(field.options||[]).map(o=>o[1])])
   if(s&&!neutral.has(s))assert.ok(Object.hasOwn(EN,s),`Missing translation: ${s}`);
 }
 for(const s of [...Object.values(PROMPTS),...STAGES.flat()])assert.ok(Object.hasOwn(EN,s),s);
 for(const [fr,en] of Object.entries(EN)){
  assert.ok(en.trim(),fr);assert.deepEqual(placeholders(en),placeholders(fr),fr);
 }
 assert.deepEqual(Object.keys(PAGE.fr).sort(),Object.keys(PAGE.en).sort());
 assert.equal(Object.keys(METHODS_EN).length,5);
 setLanguage('en');assert.equal(t('Centre {centre}',{centre:'C'}),'Centre C');
 setLanguage('fr');assert.equal(t('Non défini'),'Non défini');
});

test('the five bilingual links and 56 catalogue translations keep source identity',async()=>{
 const index=await readJSON('data/module_index.json');
 assert.equal(index.branch,'master');assert.equal(index.modules.length,5);
 for(const m of index.modules){
  assert.equal(m.id,`case-${m.number}`);
  assert.equal(m.notebook_en,m.notebook.replace('notebooks/','notebooks/en/'));
  for(const k of ['title','subtitle','short_title','objective','question'])assert.ok(m.en[k]);
 }
 const books=await readJSON('data/books_catalogue.json'),legal=await readJSON('law/legal.json');
 assert.equal(books.items.length,26);assert.equal(legal.items.length,30);
 for(const b of books.items){assert.equal(b.title,b.full_title);for(const k of ['status_en','description_en','question_en'])assert.ok(b[k],`${b.id}/${k}`);}
 for(const l of legal.items){for(const k of ['title_en','description_en','status_en'])assert.ok(l[k],`${l.id}/${k}`);assert.ok(!l.url||l.url.startsWith('https://'));}
});

// A small DOM adapter exercises the real application module and event handlers.
// This is an integration check, not a visual browser/layout test.
test('language changes preserve all scenario values, answers and active case; exports follow the language',async()=>{
 const elements=new Map(),details=new Map(),forms=new Map(),handlers={},downloads=[],blobs=new Map();
 let blobId=0;
 function attrs(text){const out={};for(const m of text.matchAll(/([\w-]+)(?:="([^"]*)")?/g))out[m[1]]=m[2]??true;return out;}
 class Element{
  constructor(tag='div',id=''){this.tagName=tag.toUpperCase();this.id=id;this.dataset={};this.attributes={};this.children=[];this.listeners={};this.value='';this.open=false;this.hidden=false;this._html='';}
  set innerHTML(html){this._html=html;if(this.id==='lab-panels')parsePanels(html);if(this.id==='case-tabs')for(const m of html.matchAll(/<a\b([^>]*)>/g)){const a=attrs(m[1]);const node=new Element('a',a.id);elements.set(a.id,node);}}
  get innerHTML(){return this._html;}
  setAttribute(k,v){this.attributes[k]=String(v);}
  getAttribute(k){return this.attributes[k]??null;}
  addEventListener(type,fn){this.listeners[type]=fn;}
  append(...nodes){this.children.push(...nodes);for(const n of nodes){n.parent=this;if(n.tagName==='DETAILS')details.set(n.dataset.detailId,n);}}
  replaceChildren(...nodes){for(const n of this.children)if(n.tagName==='DETAILS')details.delete(n.dataset.detailId);this.children=[];this.append(...nodes);}
  querySelector(selector){return selector==='details'?this.children.find(e=>e.tagName==='DETAILS')||null:null;}
  querySelectorAll(selector){if(this.tagName==='FORM')return this.inputs.filter(e=>selector==='[data-param]'||e.dataset.param===selector.match(/="(.*?)"/)?.[1]);return [];}
  closest(selector){if(selector==='form')return this.form;return selector==='[data-export]'&&this.dataset.export?this:selector==='[data-reset]'&&this.dataset.reset?this:selector==='[data-stage]'&&this.dataset.stage!==undefined?this:null;}
  matches(selector){if(selector==='[data-param]')return !!this.dataset.param;if(selector==='input[type=range][data-param]')return this.type==='range'&&!!this.dataset.param;if(selector==='.reflection textarea')return this.tagName==='TEXTAREA';return false;}
  focus(){document.activeElement=this;}
  click(){if(this.tagName==='A'&&this.download)downloads.push({name:this.download,blob:blobs.get(this.href)});}
  remove(){}
 }
 function node(id){if(!elements.has(id))elements.set(id,new Element('div',id));return elements.get(id);}
 function parsePanels(html){
  let form=null;
  for(const m of html.matchAll(/<(\/?)(form|input|select|textarea|details|section)\b([^>]*)>/g)){
   const [,end,tag,raw]=m;if(end){if(tag==='form')form=null;continue;}
   const a=attrs(raw),e=new Element(tag,a.id||'');e.dataset=Object.fromEntries(Object.entries(a).filter(([k])=>k.startsWith('data-')).map(([k,v])=>[k.slice(5).replace(/-([a-z])/g,(_,c)=>c.toUpperCase()),v]));
   if(a.id)elements.set(a.id,e);
   if(tag==='form'){e.inputs=[];forms.set(Number(e.dataset.case),e);form=e;}
   if(tag==='details')details.set(e.dataset.detailId,e);
   if(['input','select'].includes(tag)){e.type=a.type||'select';e.value=String(a.value??'');e.min=String(a.min??'');e.max=String(a.max??'');e.checked=!!a.checked;e.form=form;Object.defineProperty(e,'valueAsNumber',{get(){return Number(this.value);}});form?.inputs.push(e);}
  }
 }
 globalThis.document={documentElement:{},title:'',activeElement:null,body:new Element('body'),
  querySelector(s){if(s.startsWith('#'))return node(s.slice(1));if(s.startsWith('form['))return forms.get(Number(s.match(/"(\d+)"/)[1]));return node(s);},
  querySelectorAll(s){if(s.startsWith('details['))return [...details.values()].filter(e=>!s.includes('[open]')||e.open);return [];},
  createElement:tag=>new Element(tag),addEventListener:(type,fn)=>{handlers[type]=fn;}};
 globalThis.location=new URL('https://example.test/?lang=fr#case-1');
 globalThis.history={replaceState(_a,_b,url){globalThis.location=new URL(url,location.href);}};
 const windowHandlers={};globalThis.window={innerWidth:1000,scrollY:0,scrollTo(){},addEventListener:(type,fn)=>{windowHandlers[type]=fn;}};
 globalThis.fetch=async path=>({ok:true,json:()=>readJSON(path)});
 URL.createObjectURL=blob=>{const key=`blob:test-${++blobId}`;blobs.set(key,blob);return key;};URL.revokeObjectURL=()=>{};
 await import('../assets/lab.js');
 for(let i=0;i<100&&(!node('books-catalogue').children.length||!node('legal-content').children.length);i++)await new Promise(r=>setTimeout(r,5));
 assert.ok(node('results-5').innerHTML.includes('161'));
 const change=(n,key,value)=>{const input=node(`c${n}-${key}`);if(input.type==='checkbox')input.checked=value;else input.value=String(value);handlers.change({target:input});};
 change(1,'fs',1000);change(2,'prevalence',10);change(3,'reviewers',3);change(4,'aC',false);change(5,'events',3);
 for(let n=1;n<=5;n++){node(`note-${n}`).value=`Réponse ${n} : je vérifie le contexte.`;handlers.input({target:node(`note-${n}`)});}
 details.get('method-3').open=true;location.hash='#case-4';windowHandlers.hashchange();
 const language=node('language');language.value='en';language.listeners.change({target:language});
 assert.equal(document.documentElement.lang,'en');assert.equal(location.search,'?lang=en');assert.equal(location.hash,'#case-4');
 assert.equal(node('tab-case-4').getAttribute('aria-selected'),'true');assert.equal(details.get('method-3').open,true);
 assert.equal(node('c1-fs').value,'1000');assert.equal(node('c2-prevalence').value,'10');assert.equal(node('c3-reviewers').value,'3');assert.equal(node('c4-aC').checked,false);assert.equal(node('c5-events').value,'3');
 for(let n=1;n<=5;n++)assert.equal(node(`note-${n}`).value,`Réponse ${n} : je vérifie le contexte.`);
 assert.ok(node('lab-panels').innerHTML.includes('/blob/master/notebooks/en/'));
 assert.ok(node('results-4').innerHTML.includes('0.035'));
 assert.ok(node('results-5').innerHTML.includes('€217,750'));
 const rendered=node('lab-panels').innerHTML+Array.from({length:5},(_,i)=>node(`results-${i+1}`).innerHTML).join('');
 assert.ok(!rendered.includes('error-box'));assert.ok(!/>undefined</.test(rendered));
 for(const [fr,en] of Object.entries(EN))if(fr!==en&&fr.length>18&&!fr.includes('{')&&!fr.includes('<'))assert.ok(!rendered.includes(fr),`Untranslated rendered text: ${fr}`);
 const exportOne=(n,type)=>{const button=new Element('button');button.dataset={case:String(n),export:type};handlers.click({target:button});};
 for(let n=1;n<=5;n++){exportOne(n,'json');exportOne(n,'csv');}exportOne(4,'fhir');
 assert.equal(downloads.length,11);
 const reports=[];for(const d of downloads.filter(d=>d.name.endsWith('report_en.json'))){const r=JSON.parse(await d.blob.text());reports.push(r);assert.equal(r.language,'en');assert.ok(r.source_notebook.includes('/notebooks/en/'));assert.ok(r.student_note.startsWith('Réponse'));}
 assert.equal(reports[0].results.rawBytes,3600000);assert.ok(Math.abs(reports[1].results.ppv-2/3)<1e-12);assert.equal(reports[2].results.capacity,240);assert.ok(Math.abs(reports[3].results.federation.weighted-.035)<1e-12);assert.equal(reports[4].results.totalCost,217750);
 assert.equal(reports[2].results.gates[0].label,'Measurement valid for this use');
 const csv=downloads.find(d=>d.name==='mias_case_3_results_en.csv');assert.ok((await csv.blob.text()).startsWith('"condition";"passed";"value";"limit"'));
 const fhir=JSON.parse(await downloads.at(-1).blob.text());assert.equal(fhir.code.coding[0].display,'Synthetic ECG teaching signal');
 language.value='fr';language.listeners.change({target:language});assert.equal(document.documentElement.lang,'fr');assert.equal(node('tab-case-4').getAttribute('aria-selected'),'true');assert.equal(node('c5-events').value,'3');assert.equal(node('note-3').value,'Réponse 3 : je vérifie le contexte.');assert.ok(node('results-3').innerHTML.includes('Courbe verte'));assert.ok(!node('results-3').innerHTML.includes('toy'));
 exportOne(5,'json');const frReport=JSON.parse(await downloads.at(-1).blob.text());assert.deepEqual(frReport.parameters,reports[4].parameters);assert.equal(frReport.results.totalCost,reports[4].results.totalCost);assert.ok(!frReport.source_notebook.includes('/notebooks/en/'));
});

/** Pure numerical teaching models. No network, patient data or clinical decisions. */
export const DEFAULTS = {
  1: {fs:500, minutes:30, packetSamples:50, loss:5, radioMs:2, battery:180, clockPpm:50},
  2: {prevalence:1, sensitivity:90, specificity:95, population:10000, windows:20, trainPct:80, calibrationShift:0},
  3: {quality:100, age:30, evidence:true, clinician:true, reviewers:2, arrivals:200, reviewMinutes:3, hoursEach:4, score:98, auditN:200, errorBound:3, delayBound:2, ageRatio:0.5},
  4: {nA:100,nB:300,nC:600,dA:0.02,dB:0.04,dC:-0.01,aA:true,aB:true,aC:true,samples:5000,period:2,unit:'mV',absent:false},
  5: {people:100,events:2,reviewMinutes:3,days:250,hourly:45,reviewers:2,hoursEach:4,integration:20000,training:5000,operations:12000,sensor:120,stage:0}
};
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
function finite(x,name){if(!Number.isFinite(Number(x)))throw new Error(`${name} doit être fini.`);return Number(x);}
function nonnegative(x,name){x=finite(x,name);if(x<0)throw new Error(`${name} doit être positif ou nul.`);return x;}
function positive(x,name){x=finite(x,name);if(x<=0)throw new Error(`${name} doit être strictement positif.`);return x;}
function proportion(x,name){x=finite(x,name);if(x<0||x>100)throw new Error(`${name} doit être entre 0 et 100.`);return x/100;}
export function seededRandom(seed=42){let state=seed>>>0;return()=>{state=(1664525*state+1013904223)>>>0;return state/4294967296;};}
export function syntheticEcg(t){const phase=t%0.86;const g=(mu,s,a)=>a*Math.exp(-0.5*((phase-mu)/s)**2);return g(.15,.025,.12)+g(.29,.012,-.15)+g(.31,.009,1.05)+g(.34,.015,-.24)+g(.55,.055,.25)+.04*Math.sin(2*Math.PI*.3*t);}
export function acquisition(p){
  const fs=positive(p.fs,'Fréquence'),seconds=positive(p.minutes,'Durée')*60;
  const packetSamples=positive(p.packetSamples,'Échantillons par paquet'),loss=proportion(p.loss,'Perte');
  const count=Math.floor(fs*seconds),packets=Math.ceil(count/packetSamples),pps=fs/packetSamples;
  const demandDuty=pps*nonnegative(p.radioMs,'Temps radio')/1000,duty=Math.min(1,demandDuty);
  const current=.02+(8-.02)*duty,batteryHours=nonnegative(p.battery,'Capacité')/current;
  const rand=seededRandom(42),packetLost=new Map(),rows=[];
  for(let i=0;i<Math.floor(fs*3);i++){const packet=Math.floor(i/packetSamples);if(!packetLost.has(packet))packetLost.set(packet,rand()<loss);rows.push({time_s:i/fs,amplitude_synthetique:syntheticEcg(i/fs),present:!packetLost.get(packet),packet});}
  return {sampleCount:count,rawBytes:count*2,bitrate:fs*16,packets,packetsPerSecond:pps,packetDurationMs:packetSamples/fs*1000,expectedCoverage:1-loss,expectedMissingSeconds:seconds*loss,meanCurrentMa:current,batteryHours,duty,radioSaturated:demandDuty>1,clockDriftMs:seconds*finite(p.clockPpm,'Dérive')/1000,rows};
}
export function groupMixingProbability(windows,trainProbability){
  if(!Number.isInteger(windows)||windows<1)throw new Error('Au moins une fenêtre entière par personne.');
  if(trainProbability<0||trainProbability>1)throw new Error('Probabilité entre zéro et un.');
  return 1-trainProbability**windows-(1-trainProbability)**windows;
}
export function confusion(n,prevalence,sensitivity,specificity){
  n=nonnegative(n,'Effectif');for(const [k,v] of Object.entries({prevalence,sensitivity,specificity}))if(!Number.isFinite(v)||v<0||v>1)throw new Error(`${k}: probabilité entre 0 et 1.`);
  const tp=n*prevalence*sensitivity,fn=n*prevalence*(1-sensitivity),tn=n*(1-prevalence)*specificity,fp=n*(1-prevalence)*(1-specificity);
  return {tp,fn,tn,fp,ppv:tp+fp>0?tp/(tp+fp):null,npv:tn+fn>0?tn/(tn+fn):null,positiveCount:tp+fp};
}
export function validation(p){
  const c=confusion(p.population,proportion(p.prevalence,'Prévalence'),proportion(p.sensitivity,'Sensibilité'),proportion(p.specificity,'Spécificité'));
  const shift=finite(p.calibrationShift,'Décalage'),observed=[.1,.4,.6,.9],predicted=[.1,.3,.7,.9].map(v=>clamp(v+shift,.01,.99));
  const bins=predicted.map((q,i)=>({predicted:q,observed:observed[i],n:10,positives:Math.round(observed[i]*10)}));
  const brier=bins.reduce((s,b)=>s+b.positives*(1-b.predicted)**2+(b.n-b.positives)*b.predicted**2,0)/40;
  const ece=bins.reduce((s,b)=>s+Math.abs(b.predicted-b.observed),0)/4;
  const ppvCurve=Array.from({length:101},(_,i)=>({x:i/200,y:confusion(1,i/200,p.sensitivity/100,p.specificity/100).ppv}));
  return {...c,mixing:groupMixingProbability(Number(p.windows),p.trainPct/100),brier,ece,bins,ppvCurve};
}
export function hclm(p){
  const reviewers=nonnegative(p.reviewers,'Réviseurs'),minutes=positive(p.reviewMinutes,'Durée de revue'),hours=nonnegative(p.hoursEach,'Heures disponibles');
  const capacity=reviewers*hours*60/minutes,arrivals=nonnegative(p.arrivals,'Demandes'),load=capacity>0?arrivals/capacity:null;
  const checks=[
    {key:'reviewer',label:'Réviseur habilité joignable',pass:Boolean(p.clinician)&&reviewers>=1,value:reviewers,limit:'≥ 1 et autorité confirmée'},
    {key:'load',label:'Rapport de charge',pass:load!==null&&load<=.9,value:load,limit:'≤ 0,9 (hypothèse)'},
    {key:'age',label:'Âge relatif dans la file',pass:nonnegative(p.ageRatio,'Âge relatif')<=1,value:p.ageRatio,limit:'≤ 1'},
    {key:'deadline',label:'Borne de risque de délai',pass:proportion(p.delayBound,'Borne délai')<=.05,value:p.delayBound/100,limit:'≤ 5 % (hypothèse)'},
    {key:'audit',label:'Nombre de cas audités',pass:nonnegative(p.auditN,'Audit')>=100,value:p.auditN,limit:'≥ 100 (hypothèse)'},
    {key:'error',label:'Borne d’erreur de revue',pass:proportion(p.errorBound,'Borne erreur')<=.05,value:p.errorBound/100,limit:'≤ 5 % (hypothèse)'}
  ];
  const dataPass=proportion(p.quality,'Qualité')>=.95&&nonnegative(p.age,'Âge mesure')<=120;
  const proofPass=Boolean(p.evidence),capacityPass=checks.every(c=>c.pass),reviewAllowed=dataPass&&proofPass&&capacityPass;
  const actions=['Conserver l’historique et ses limites'];if(reviewAllowed)actions.push('Proposer une revue dans ce contrat pédagogique');
  return {capacity,load,checks,dataPass,proofPass,capacityPass,reviewAllowed,actions,score:proportion(p.score,'Score'),failed:checks.filter(c=>!c.pass).map(c=>c.label),gates:[{label:'Mesure valable pour cet usage',pass:dataPass},{label:'Preuve applicable',pass:proofPass},{label:'Déférence exécutable et autorisée',pass:capacityPass}]};
}
export function federated(p){
  const centres=['A','B','C'].map(k=>({centre:k,n:nonnegative(p[`n${k}`],`Effectif ${k}`),delta:finite(p[`d${k}`],`Mise à jour ${k}`),active:Boolean(p[`a${k}`])}));
  const total=centres.reduce((s,c)=>s+(c.active?c.n:0),0),valid=centres.filter(c=>c.active&&c.n>0);
  const rows=centres.map(c=>({...c,weight:total>0&&c.active?c.n/total:0}));
  return {rows,total,weighted:total>0?rows.reduce((s,c)=>s+c.weight*c.delta,0):null,equal:valid.length?valid.reduce((s,c)=>s+c.delta,0)/valid.length:null};
}
export function fhirContract(p){
  const samples=nonnegative(p.samples,'Échantillons'),period=positive(p.period,'Période');
  const checks=[{label:'5 000 échantillons attendus',pass:samples===5000},{label:'Période de 2 ms',pass:period===2},{label:'Unité UCUM mV du contrat',pass:p.unit==='mV'},{label:'Valeur sans raison d’absence concurrente',pass:!p.absent}];
  return {checks,pass:checks.every(c=>c.pass),sampleCount:samples,period,nominalSeconds:samples*period/1000,firstLastSeconds:samples>0?(samples-1)*period/1000:0};
}
export function fhirObservation(p){
  const n=Math.floor(nonnegative(p.samples,'Échantillons'));
  const o={resourceType:'Observation',id:'ecg-demo-001',status:'final',code:{coding:[{system:'https://example.org/cours-mias',code:'ecg-demo',display:'Signal ECG pédagogique synthétique'}]},subject:{reference:'Patient/participant-demo'},device:{reference:'Device/capteur-demo'},effectivePeriod:{start:'2027-01-13T08:30:00+01:00',end:'2027-01-13T08:30:10+01:00'},issued:'2027-01-13T08:30:11+01:00',valueSampledData:{origin:{value:0,unit:p.unit,system:'http://unitsofmeasure.org',code:p.unit},period:Number(p.period),dimensions:1,data:Array.from({length:n},(_,i)=>syntheticEcg(i*Number(p.period)/1000).toFixed(4)).join(' ')}};
  if(p.absent)o.dataAbsentReason={coding:[{system:'http://terminology.hl7.org/CodeSystem/data-absent-reason',code:'unknown'}]};
  return o;
}
export function economics(p){
  const people=nonnegative(p.people,'Personnes'),events=nonnegative(p.events,'Événements'),minutes=positive(p.reviewMinutes,'Durée revue'),days=positive(p.days,'Jours'),hourly=nonnegative(p.hourly,'Coût horaire');
  const arrivals=people*events,requiredHours=arrivals*minutes/60,availableHours=nonnegative(p.reviewers,'Réviseurs')*nonnegative(p.hoursEach,'Heures'),capacity=availableHours*60/minutes;
  const deficitHours=Math.max(0,requiredHours-availableHours),annualHours=requiredHours*days,reviewCost=annualHours*hourly;
  const otherCost=nonnegative(p.integration,'Intégration')+nonnegative(p.training,'Formation')+nonnegative(p.operations,'Exploitation')+people*nonnegative(p.sensor,'Capteur');
  return {arrivals,requiredHours,availableHours,capacity,deficitHours,annualDeficit:deficitHours*days,annualHours,reviewCost,otherCost,totalCost:reviewCost+otherCost,load:availableHours>0?requiredHours/availableHours:null,backlog:Array.from({length:31},(_,day)=>({day,cases:day*Math.max(0,arrivals-capacity)})),costs:[{label:'Revues requises',value:reviewCost},{label:'Intégration',value:Number(p.integration)},{label:'Formation',value:Number(p.training)},{label:'Exploitation fixe',value:Number(p.operations)},{label:'Capteurs',value:people*Number(p.sensor)}]};
}

import {DEFAULTS,acquisition,validation,hclm,federated,fhirContract,fhirObservation,economics} from './models.js';
import {FIELDS,METHODS,PROMPTS,STAGES,field,check} from './content.js';
import {t,getLanguage,getLocale,setLanguage,PAGE,METHODS_EN,LESSONS,METHODS_EXTRA} from './i18n.js';

const $=(s,root=document)=>root.querySelector(s);
const fmt=(x,d=2)=>x===null||!Number.isFinite(x)?t('Non défini'):new Intl.NumberFormat(getLocale(),{maximumFractionDigits:d}).format(x);
const pct=(x,d=1)=>x===null?t('Non défini'):`${fmt(x*100,d)} %`;
const eur=x=>new Intl.NumberFormat(getLocale(),{style:'currency',currency:'EUR',maximumFractionDigits:0}).format(x);
const esc=x=>String(x).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let index,svgId=0,activeCase='case-1';const state={},results={},notes={},resources={};
const localModule=m=>{
 const lang=getLanguage();
 if(lang==='fr')return m;
 const lesson=LESSONS[lang]?.[m.number]||m.en;
 return {...m,...lesson,duration:lang==='vi'?m.duration.replace('min','phút'):m.duration,notebook:m.notebook_en};
};
const modules=()=>index.modules.map(localModule);
const translatedResult=value=>Array.isArray(value)?value.map(translatedResult):value&&typeof value==='object'?Object.fromEntries(Object.entries(value).map(([k,v])=>[k,translatedResult(v)])):typeof value==='string'?t(value):value;
function metric(value,label,detail='',warning=false){return `<div class="metric${warning?' warning':''}"><span class="value">${esc(value)}</span><span class="label">${esc(t(label))}</span>${detail?`<small>${esc(t(detail))}</small>`:''}</div>`;}
function chartCard(title,svg,caption){return `<figure class="chart-card"><h3>${t(title)}</h3>${svg}<figcaption class="chart-caption">${t(caption)}</figcaption></figure>`;}
function svgStart(title,desc,height=260,width=640){const id=`chart-${++svgId}`;return `<svg class="chart" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="${id}-title ${id}-desc"><title id="${id}-title">${esc(t(title))}</title><desc id="${id}-desc">${esc(t(desc))}</desc>`;}
function lineChart({title,desc,series,xmin=0,xmax=1,ymin=0,ymax=1,xlabel='',ylabel='',percentX=false,percentY=false,diagonal=false,areas=[]}){
  const W=window.innerWidth<500?360:640,H=260,L=55,R=20,T=27,B=49,x=v=>L+(v-xmin)/(xmax-xmin)*(W-L-R),y=v=>H-B-(v-ymin)/(ymax-ymin)*(H-T-B);let out=svgStart(title,desc,H,W);
  for(let i=0;i<5;i++){const xv=xmin+(xmax-xmin)*i/4,yv=ymin+(ymax-ymin)*i/4;out+=`<line class="grid" x1="${L}" x2="${W-R}" y1="${y(yv)}" y2="${y(yv)}"/><text x="${L-9}" y="${y(yv)+4}" text-anchor="end">${percentY?pct(yv,0):fmt(yv,2)}</text><text x="${x(xv)}" y="${H-B+22}" text-anchor="middle">${percentX?pct(xv,0):fmt(xv,2)}</text>`;}
  for(const a of areas)out+=`<rect x="${x(a[0])}" y="${T}" width="${Math.max(1,x(a[1])-x(a[0]))}" height="${H-T-B}" fill="#c2584526"/>`;
  if(diagonal)out+=`<path class="baseline" d="M ${x(0)} ${y(0)} L ${x(1)} ${y(1)}"/>`;
  for(const s of series){let path='',open=false;for(const p of s.points){if(p.y===null||!Number.isFinite(p.y)){open=false;continue;}path+=`${open?'L':'M'}${x(p.x).toFixed(2)},${y(p.y).toFixed(2)} `;open=true;}out+=`<path class="series" d="${path}" style="stroke:${s.color||'#086f74'};${s.dashed?'stroke-dasharray:4 4':''}"/>`;if(s.dots)for(const p of s.points)if(p.y!==null)out+=`<circle cx="${x(p.x)}" cy="${y(p.y)}" r="4" fill="${s.color||'#086f74'}"/>`;}
  out+=`<line class="axis" x1="${L}" x2="${W-R}" y1="${H-B}" y2="${H-B}"/><text x="${(L+W-R)/2}" y="${H-5}" text-anchor="middle">${esc(t(xlabel))}</text><text x="${L}" y="14">${esc(t(ylabel))}</text></svg>`;return out;
}
function horizontalBars(title,rows,{signed=false,money=false}={}){const W=window.innerWidth<500?420:640,H=rows.length*44+50,L=138,R=106,T=19,values=rows.map(r=>r.value),max=Math.max(.0001,...values.map(Math.abs)),left=signed?-max:0,right=max,x=v=>L+(v-left)/(right-left)*(W-L-R);let out=svgStart(title,rows.map(r=>`${t(r.label)}: ${fmt(r.value,5)}`).join('; '),H,W);rows.forEach((r,i)=>{const yy=T+i*44,xx=x(Math.min(0,r.value)),width=Math.max(1,Math.abs(x(r.value)-x(0)));out+=`<text x="${L-10}" y="${yy+19}" text-anchor="end">${esc(t(r.label))}</text><rect x="${xx}" y="${yy}" width="${width}" height="29" rx="4" fill="${r.value<0?'#b46c31':'#086f74'}"/><text x="${W-R+9}" y="${yy+19}">${esc(money?eur(r.value):fmt(r.value,5))}</text>`;});out+=`<line class="axis" x1="${x(0)}" x2="${x(0)}" y1="${T-5}" y2="${H-25}"/></svg>`;return out;}
function statusList(checks){return `<ul class="status-list">${checks.map(c=>`<li><span>${esc(t(c.label))}${c.limit?`<small style="display:block;color:var(--muted)">${esc(t(c.limit))}</small>`:''}</span><span class="status ${c.pass?'ok':'fail'}">${t(c.pass?'Satisfait':'Non satisfait')}</span></li>`).join('')}</ul>`;}
function interpretation(text,warning=false){return `<div class="interpretation${warning?' warning':''}"><p>${t(text)}</p></div>`;}
function inputHtml(n,f){const id=`c${n}-${f.key}`,v=state[n][f.key],help=f.help?`<small id="${id}-help">${esc(t(f.help))}</small>`:'';if(f.type==='checkbox')return `<div class="field"><label class="checkbox-label" for="${id}"><input type="checkbox" id="${id}" data-param="${f.key}" ${v?'checked':''} ${help?`aria-describedby="${id}-help"`:''}><span>${esc(t(f.label))}</span></label>${help}</div>`;if(f.type==='select')return `<div class="field"><label for="${id}">${esc(t(f.label))}</label><select id="${id}" data-param="${f.key}">${f.options.map(([value,label])=>`<option value="${esc(value)}" ${v===value?'selected':''}>${esc(t(label))}</option>`).join('')}</select></div>`;return `<div class="field"><label for="${id}">${esc(t(f.label))}</label><div class="number-row"><input type="number" id="${id}" data-param="${f.key}" min="${f.min}" max="${f.max}" step="${f.step}" value="${v}" ${help?`aria-describedby="${id}-help"`:''}><span class="unit">${esc(t(f.unit))}</span></div>${f.range?`<input type="range" data-param="${f.key}" min="${f.min}" max="${f.max}" step="${f.step}" value="${v}" aria-label="${esc(t(f.label))} — ${t('curseur')}">`:''}${help}</div>`;}
function centresHtml(){return ['A','B','C'].map(k=>`<fieldset class="centre-fields"><legend>${t('Centre {centre}',{centre:k})}</legend>${inputHtml(4,check(`a${k}`,t('Le centre {centre} participe',{centre:k})))}${inputHtml(4,field(`n${k}`,'Personnes uniques',0,2000,50,'pers.','',false))}${inputHtml(4,field(`d${k}`,'Mise à jour d’une coordonnée',-.1,.1,.005,'','Nombre abstrait, même modèle initial.'))}</fieldset>`).join('');}
function colab(m){return `https://colab.research.google.com/github/${index.repository}/blob/${index.branch}/${m.notebook}`;}
function buildPanels(){
  $('#case-tabs').innerHTML=modules().map(m=>`<a href="#${m.id}" role="tab" id="tab-${m.id}" aria-controls="${m.id}" aria-selected="false" tabindex="-1"><span class="tab-number">0${m.number}</span>${esc(m.short_title)}</a>`).join('');
  $('#lab-panels').innerHTML=modules().map(m=>{const n=m.number;return `<section class="lab-panel" id="${m.id}" role="tabpanel" aria-labelledby="tab-${m.id}" hidden><header class="panel-heading"><div><p class="eyebrow">${t('Cas {number} / 5 · {duration}',{number:n,duration:esc(m.duration)})}</p><h2>${esc(m.title)}</h2><p>${esc(m.subtitle)}</p></div><a class="button primary" href="${colab(m)}" target="_blank" rel="noopener">${t('Ouvrir dans Colab ↗')}</a></header><div class="panel-body"><aside class="controls"><h3>${t('Vos hypothèses')}</h3><p class="controls-intro">${t('Modifier un paramètre met à jour les résultats.')}</p><form class="controls-form" data-case="${n}" aria-label="${t('Paramètres du cas {number}',{number:n})}"><div class="basic-fields">${n===4?centresHtml():FIELDS[n].basic.map(f=>inputHtml(n,f)).join('')}</div><details data-detail-id="params-${n}"><summary>${t(n===4?'Contrat de données FHIR':'Paramètres complémentaires')}</summary>${FIELDS[n].advanced.map(f=>inputHtml(n,f)).join('')}</details><button class="button ghost small" type="button" data-reset="${n}">${t('↺ Réinitialiser les paramètres')}</button></form></aside><div class="results" id="results-${n}" aria-label="${t('Résultats du cas {number}',{number:n})}"></div></div><div class="panel-learning"><div class="learning-grid"><details data-detail-id="method-${n}"><summary>${t('Méthode, symboles et limites')}</summary>${METHODS_EXTRA[getLanguage()]?.[n]||(getLanguage()==='en'?METHODS_EN[n]:METHODS[n])}</details><div class="reflection"><label for="note-${n}">${t('À expliquer en binôme')}</label><p>${t(PROMPTS[n])}</p><textarea id="note-${n}" placeholder="${t('Votre hypothèse, votre observation et la prochaine preuve à chercher.')}" aria-label="${t('Réponse pédagogique au cas {number}',{number:n})}"></textarea></div></div><div class="export-bar"><span class="chart-caption">${t('Exporter ce scénario et garder une trace de votre raisonnement.')}</span><div class="button-group"><button class="button small" data-export="csv" data-case="${n}">${t('Résultats CSV')}</button><button class="button small" data-export="json" data-case="${n}">${t('Rapport JSON')}</button>${n===4?`<button class="button small" data-export="fhir" data-case="4">${t('Observation FHIR')}</button>`:''}</div></div><p class="export-status" id="export-status-${n}" role="status" aria-live="polite"></p></div></section>`;}).join('');
  $('#notebook-grid').innerHTML=modules().map(m=>`<article class="notebook-card"><p class="eyebrow">${t('Cas {number} · {duration}',{number:m.number,duration:esc(m.duration)})}</p><h3>${esc(m.title)}</h3><p>${esc(m.objective)}</p><div class="button-group"><a class="button primary small" href="${colab(m)}" target="_blank" rel="noopener">Colab ↗</a><a class="button small" href="${m.notebook}" download>${t('Télécharger .ipynb')}</a></div></article>`).join('');
  index.modules.forEach(m=>{updateCase(m.number);$(`#note-${m.number}`).value=notes[m.number]||'';});
}
function updateCase(n){const p=state[n],target=$(`#results-${n}`);let html='',r;
  try{
  if(n===1){r=acquisition(p);const missing=[];let start=null;r.rows.forEach((row,i)=>{if(!row.present&&start===null)start=row.time_s;if(start!==null&&(row.present||i===r.rows.length-1)){missing.push([start,row.time_s]);start=null;}});
    html=`<div class="metrics">${metric(`${fmt(r.rawBytes/1e6)} ${getLanguage()==='fr'?'Mo':'MB'}`,'Volume brut sur la durée','16 bits, hors métadonnées')}${metric(pct(r.expectedCoverage),'Couverture attendue','Sous pertes indépendantes')}${metric(`${fmt(r.batteryHours,0)} h`,'Autonomie idéalisée','Radio seule, hypothèses du cours')}${metric(`${fmt(r.packets,0)}`,'Paquets applicatifs')}${metric(`${fmt(r.clockDriftMs)} ms`,'Dérive d’horloge cumulée')}${metric(`${fmt(r.meanCurrentMa,3)} mA`,'Courant radio moyen',r.radioSaturated?'Budget radio saturé':'Repos 0,02 mA ; actif 8 mA',r.radioSaturated)}</div>`;
    html+=chartCard('Voir les absences, garder leur position',lineChart({title:'Trois secondes de signal synthétique avec paquets manquants',desc:'Courbe interrompue lorsque le paquet simulé est perdu. Les bandes roses situent les absences.',series:[{points:r.rows.map(d=>({x:d.time_s,y:d.present?d.amplitude_synthetique:null}))}],xmin:0,xmax:3,ymin:-.4,ymax:1.2,xlabel:'Temps de mesure (s)',ylabel:'Amplitude synthétique (unité arbitraire)',areas:missing}),'Extrait de 3 s ; graine fixe. Une absence n’est pas remplacée par une valeur nulle.');
    html+=`<div class="formula">${t("<strong>Volume</strong> = fréquence × durée × 2 octets. <strong>Autonomie</strong> = capacité en mAh / courant moyen en mA.")}</div>`;
    html+=interpretation(t('À ces hypothèses, un paquet couvre <strong>{duration} ms</strong> et le signal brut représente <strong>{rate} bit/s</strong>. La perte attendue couvre {missing} s sur l’enregistrement.',{duration:fmt(r.packetDurationMs),rate:fmt(r.bitrate,0),missing:fmt(r.expectedMissingSeconds)})+(r.radioSaturated?' '+t('Le temps radio demandé dépasse 100 % : le calendrier d’émission est irréalisable dans ce modèle.'):''),r.radioSaturated);
  }
  if(n===2){r=validation(p);html=`<div class="metrics">${metric(pct(r.ppv),'Valeur prédictive positive','Parmi les résultats positifs')}${metric(fmt(r.positiveCount,1),'Résultats positifs attendus')}${metric(pct(r.mixing),'Personnes dans les deux ensembles','Si partage indépendant des fenêtres',r.mixing>.5)}${metric(fmt(r.brier,4),'Brier des 40 cas construits')}${metric(fmt(r.ece,4),'ECE des quatre groupes')}${metric(fmt(p.population,0),'Observations hypothétiques')}</div>`;
    html+=`<div class="table-scroll"><table><caption class="sr-only">${t('Matrice de confusion attendue')}</caption><thead><tr><th>${t('État réel / résultat')}</th><th>${t('Positif')}</th><th>${t('Négatif')}</th></tr></thead><tbody><tr><th>${t('Événement présent')}</th><td>${t('VP')} : ${fmt(r.tp,1)}</td><td>${t('FN')} : ${fmt(r.fn,1)}</td></tr><tr><th>${t('Événement absent')}</th><td>${t('FP')} : ${fmt(r.fp,1)}</td><td>${t('VN')} : ${fmt(r.tn,1)}</td></tr></tbody></table></div>`;
    html+=chartCard('La même sensibilité, une autre population',lineChart({title:'Valeur prédictive positive selon la prévalence',desc:'La courbe conserve la sensibilité et la spécificité choisies. Le point marque la prévalence du scénario.',series:[{points:r.ppvCurve},{points:[{x:p.prevalence/100,y:r.ppv}],dots:true,color:'#b46c31'}],xmin:0,xmax:.5,ymin:0,ymax:1,xlabel:'Prévalence hypothétique',ylabel:'Valeur prédictive positive',percentX:true,percentY:true}),'Une bonne sensibilité ne suffit pas à prévoir le nombre de faux positifs dans une population peu prévalente.');
    html+=chartCard('Calibration : annoncé et observé',lineChart({title:'Calibration de quatre groupes construits',desc:'Les points comparent la probabilité annoncée à la fréquence construite. La diagonale indique leur égalité.',series:[{points:r.bins.map(b=>({x:b.predicted,y:b.observed})),dots:true}],xmin:0,xmax:1,ymin:0,ymax:1,xlabel:'Probabilité annoncée',ylabel:'Fréquence observée dans le groupe',percentX:true,percentY:true,diagonal:true}),'Le paramètre de décalage modifie les probabilités annoncées. Quarante cas construits ne démontrent pas la calibration en population.');
    html+=`<div class="formula">${t("<strong>VPP</strong> = vrais positifs / (vrais positifs + faux positifs).")}</div>`+interpretation(r.ppv===null?'Aucun résultat positif n’est attendu : une VPP égale à zéro serait une interprétation incorrecte.':'La VPP répond à une question sur les résultats positifs ; la sensibilité répond à une question sur les événements réels. Le notebook sépare les personnes avant d’entraîner le modèle.');
  }
  if(n===3){r=hclm(p);html=`<div class="metrics">${metric(pct(r.score,0),'Score synthétique','À comparer aux conditions d’admissibilité')}${metric(fmt(r.capacity,0),'Capacité de revue par jour')}${metric(r.load===null?t('Indisponible'):fmt(r.load,2),'Demandes / capacité','Limite pédagogique 0,9',!r.capacityPass)}</div><h3>${t('Trois conditions distinctes pour cette revue')}</h3>${statusList(r.gates)}<h3>${t('La capacité de déférence : six tests')}</h3>${statusList(r.checks)}`;
    const points=Array.from({length:7},(_,i)=>({x:i,y:i*p.hoursEach*60/p.reviewMinutes}));html+=chartCard('Le nombre de personnes ne suffit pas sans leur temps',lineChart({title:'Capacité de revue selon le nombre de réviseurs',desc:'La courbe suppose la même durée par revue et le même temps disponible pour chaque personne. La ligne horizontale indique les demandes.',series:[{points,dots:true},{points:[{x:0,y:p.arrivals},{x:6,y:p.arrivals}],color:'#b46c31',dashed:true}],xmin:0,xmax:6,ymin:0,ymax:Math.max(100,p.arrivals,points[6].y)*1.12,xlabel:'Réviseurs habilités et disponibles',ylabel:'Revues / jour'}),'Courbe verte : capacité moyenne. Ligne ocre : demandes. Les délais et la qualité de revue demandent aussi leur propre preuve.');
    html+=interpretation(r.reviewAllowed?'La proposition de revue satisfait les hypothèses du scénario. La revue reste une action confiée à l’acteur habilité.':'La proposition de revue est fermée dans ce contrat. Conserver la mesure, son âge et les motifs ; appliquer uniquement une continuité séparément validée. Un score élevé ne répare ni preuve périmée ni capacité absente.',!r.reviewAllowed);
    html+=`<div class="formula">${t("<strong>Actions admissibles</strong> = sûres pour le contrat ∩ autorisées ∩ réalisables.")}</div><p class="chart-caption">${t("Action conservée dans cet exemple : {actions}.",{actions:r.actions.map(a=>esc(t(a))).join(" ; ")})}</p>`;
  }
  if(n===4){r={federation:federated(p),contract:fhirContract(p)};const f=r.federation,c=r.contract;html=`<div class="metrics">${metric(f.weighted===null?t('Non défini'):fmt(f.weighted,6),'Agrégat pondéré par personne')}${metric(f.equal===null?t('Non défini'):fmt(f.equal,6),'Moyenne égale des centres actifs')}${metric(fmt(f.total,0),'Personnes des centres participants')}</div>`;
    html+=chartCard('Contribution de chaque centre à l’agrégat',horizontalBars('Poids multiplié par mise à jour',f.rows.map(row=>({label:`${t('Centre {centre}',{centre:row.centre})}${row.active?'':' '+t('(absent)')}`,value:row.weight*row.delta})),{signed:true}),'Chaque barre représente le poids × la mise à jour. Leur somme donne la mise à jour agrégée.');
    html+=`<div class="table-scroll"><table><caption class="sr-only">${t('Effectifs et poids des centres')}</caption><thead><tr><th>${t('Centre')}</th><th>${t('Personnes')}</th><th>${t('Mise à jour')}</th><th>${t('Poids retenu')}</th></tr></thead><tbody>${f.rows.map(row=>`<tr><th>${row.centre}${row.active?'':' — '+t('absent')}</th><td>${fmt(row.n,0)}</td><td>${fmt(row.delta,3)}</td><td>${pct(row.weight,1)}</td></tr>`).join('')}</tbody></table></div>`;
    html+=interpretation(f.total===0?'Aucun effectif participant positif : il n’existe pas de moyenne à publier. Un agrégat zéro masquerait l’absence d’information.':'La population contributrice change avec la participation. Garder la trace des centres sollicités, participants et absents avant d’interpréter une différence.',f.total===0);
    html+=`<h3>${t('Contrat local d’une Observation FHIR')}</h3><p class="chart-caption">${t("Ouvrez « Contrat de données FHIR » dans les paramètres pour introduire une incohérence.")}</p>${statusList(c.checks)}<div class="formula">${t("<strong>Durée nominale</strong> = nombre × période : {nominal} s.<br><strong>Premier au dernier échantillon</strong> = (nombre − 1) × période : {span} s.",{nominal:fmt(c.nominalSeconds,3),span:fmt(c.firstLastSeconds,3)})}</div>`;
    html+=interpretation(c.pass?'Les quatre contrôles locaux passent. Le profil complet, les terminologies et les références restent à valider avant tout échange réel.':'Au moins une condition du contrat local échoue. L’export conserve le cas construit pour l’analyser ; il n’est pas présenté comme un message validé.',!c.pass);
  }
  if(n===5){r=economics(p);html=`<div class="metrics">${metric(eur(r.totalCost),'Ressources de première année')}${metric(`${fmt(r.requiredHours)} ${t('h/j')}`,'Travail de revue nécessaire')}${metric(`${fmt(r.availableHours)} ${t('h/j')}`,'Temps réellement disponible')}${metric(`${fmt(r.deficitHours)} ${t('h/j')}`,'Déficit quotidien','Moyenne sous les hypothèses',r.deficitHours>0)}${metric(`${fmt(r.annualDeficit,0)} h`,'Déficit sur l’année',t('{days} jours',{days:fmt(p.days,0)}),r.annualDeficit>0)}${metric(fmt(r.arrivals,0),'Revues demandées par jour')}</div>`;
    html+=chartCard('Le coût révèle les ressources mobilisées',horizontalBars('Décomposition du coût de première année',r.costs,{money:true}),'Même horizon de première année. Le coût des revues correspond à la demande totale, même lorsque l’équipe disponible ne peut pas l’absorber.');
    html+=chartCard('Une capacité insuffisante accumule du travail',lineChart({title:'Dossiers en attente dans un modèle de charge constante',desc:'Simulation déterministe de trente jours, file initiale vide, capacité et arrivées constantes.',series:[{points:r.backlog.map(d=>({x:d.day,y:d.cases}))}],xmin:0,xmax:30,ymin:0,ymax:Math.max(10,r.backlog[30].cases)*1.1,xlabel:'Jours d’activité',ylabel:'Dossiers de revue en attente'}),'File initiale vide, aucune priorité ni variabilité. Une file qui reste vide dans ce modèle ne garantit pas des délais acceptables dans la réalité.');
    html+=interpretation(r.deficitHours>0?t('Il manque en moyenne <strong>{reviews} revues par jour</strong>. Le total de {total} chiffre les ressources nécessaires ; il ne rend pas les personnes disponibles.',{reviews:fmt(r.arrivals-r.capacity),total:eur(r.totalCost)}):'La capacité moyenne couvre la charge du scénario. Il reste à examiner les pics, les compétences, les délais et la qualité des dispositions.',r.deficitHours>0);
    html+=`<h3>${t('Quelle preuve souhaitez-vous construire ?')}</h3><div class="stage-list">${STAGES.map((s,i)=>`<button class="stage-button" data-stage="${i}" aria-pressed="${p.stage===i}">${i+1}. ${t(s[0])}</button>`).join('')}</div><p class="stage-description">${t(STAGES[p.stage][1])}</p><p class="chart-caption">${t("Ces étapes structurent une discussion de projet. Elles ne constituent ni un calendrier réglementaire ni une autorisation automatique.")}</p>`;
  }
  results[n]=r;target.innerHTML=html;
  }catch(error){target.innerHTML=`<div class="error-box" role="alert">${esc(localizeError(error.message))}</div>`;}
}
function selectTab(id,focus=false){const valid=index.modules.some(m=>m.id===id)?id:'case-1';activeCase=valid;index.modules.forEach(m=>{const chosen=m.id===valid,tab=$(`#tab-${m.id}`);tab.setAttribute('aria-selected',String(chosen));tab.tabIndex=chosen?0:-1;$(`#${m.id}`).hidden=!chosen;if(chosen&&focus)tab.focus();});}
function rawCsvRows(n,r){
  const en=getLanguage()!=='fr';
  if(n===1)return [en?['time_s','synthetic_amplitude','present','packet']:['temps_s','amplitude_synthetique','present','paquet'],...r.rows.map(x=>[x.time_s,x.amplitude_synthetique,x.present,x.packet])];
  if(n===2)return [en?['type','name','value_1','value_2']:['type','nom','valeur_1','valeur_2'],...['tp','fn','fp','tn','ppv','mixing','brier','ece'].map(k=>[en?'indicator':'indicateur',k,r[k],'']),...r.bins.map((b,i)=>['calibration',`${en?'group':'groupe'}_${i+1}`,b.predicted,b.observed])];
  if(n===3)return [en?['condition','passed','value','limit']:['condition','satisfaite','valeur','limite'],...r.checks.map(c=>[t(c.label),c.pass,c.value,t(c.limit)]),...r.gates.map(c=>[t(c.label),c.pass,'',''])];
  if(n===4)return [en?['centre','people','participating','update','weight','contribution']:['centre','personnes','participant','mise_a_jour','poids','contribution'],...r.federation.rows.map(c=>[c.centre,c.n,c.active,c.delta,c.weight,c.weight*c.delta])];
  return [en?['type','name_or_day','value','unit']:['type','nom_ou_jour','valeur','unite'],...r.costs.map(c=>[en?'cost':'cout',t(c.label),c.value,'EUR']),[en?'indicator':'indicateur',en?'daily_shortfall':'deficit_quotidien',r.deficitHours,t('h/j')],[en?'indicator':'indicateur',en?'total_cost':'cout_total',r.totalCost,'EUR'],...r.backlog.map(d=>[en?'queue':'file',d.day,d.cases,en?'cases':'dossiers'])];
}
const csvNames={
 vi:{time_s:'thoi_gian_s',synthetic_amplitude:'bien_do_mo_phong',present:'co_du_lieu',packet:'goi',type:'loai',name:'ten',value_1:'gia_tri_1',value_2:'gia_tri_2',indicator:'chi_so',calibration:'hieu_chuan',group:'nhom',condition:'dieu_kien',passed:'dat',value:'gia_tri',limit:'gioi_han',centre:'trung_tam',people:'so_nguoi',participating:'tham_gia',update:'cap_nhat',weight:'trong_so',contribution:'dong_gop',name_or_day:'ten_hoac_ngay',unit:'don_vi',cost:'chi_phi',daily_shortfall:'thieu_hut_moi_ngay',total_cost:'tong_chi_phi',queue:'hang_doi',cases:'ho_so'},
 nl:{time_s:'tijd_s',synthetic_amplitude:'gesimuleerde_amplitude',present:'aanwezig',packet:'pakket',name:'naam',value_1:'waarde_1',value_2:'waarde_2',indicator:'indicator',calibration:'kalibratie',group:'groep',condition:'voorwaarde',passed:'voldaan',value:'waarde',limit:'grens',centre:'centrum',people:'personen',participating:'deelnemend',update:'wijziging',weight:'gewicht',contribution:'bijdrage',name_or_day:'naam_of_dag',unit:'eenheid',cost:'kosten',daily_shortfall:'dagelijks_tekort',total_cost:'totale_kosten',queue:'wachtrij',cases:'dossiers'}
};
function csvRows(n,r){
 const names=csvNames[getLanguage()],rows=rawCsvRows(n,r);
 if(!names)return rows;
 return rows.map(row=>row.map(v=>typeof v==='string'?(names[v]??v.replace(/^group_/,names.group+'_')):v));
}
function download(data,name,type){const url=URL.createObjectURL(new Blob([data],{type})),a=document.createElement('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000);}
function exportCase(n,type){
 const r=results[n],m=localModule(index.modules.find(m=>m.number===n)),en=getLanguage()!=='fr';if(!r)return;let data,name,mime;
 if(type==='csv'){data='\uFEFF'+csvRows(n,r).map(row=>row.map(v=>`"${String(v??'').replace(/"/g,'""')}"`).join(';')).join('\r\n');name=en?`mias_case_${n}_results_en.csv`:`mias_cas_${n}_resultats.csv`;mime='text/csv;charset=utf-8';}
 else if(type==='fhir'){const observation=fhirObservation(state[n]);observation.code.coding[0].display=t(observation.code.coding[0].display);data=JSON.stringify(observation,null,2);name=en?'mias_fhir_observation_example_en.json':'mias_observation_fhir_exemple.json';mime='application/json';}
 else{data=JSON.stringify({course:LESSONS[getLanguage()]?PAGE[getLanguage()].title.replace('<br>',' '):en?index.course_en:index.course,version:index.version,language:getLanguage(),module:m.title,created_at:new Date().toISOString(),nature:t('Scénario pédagogique à données synthétiques.'),parameters:state[n],results:translatedResult(r),question:t(PROMPTS[n]),student_note:$(`#note-${n}`).value,source_notebook:colab(m)},null,2);name=en?`mias_case_${n}_report_en.json`:`mias_cas_${n}_rapport.json`;mime='application/json';}
 if(LESSONS[getLanguage()])name=name.replace('_en.','_'+getLanguage()+'.');
 download(data,name,mime);$(`#export-status-${n}`).textContent=t('Export préparé : {name}',{name});
}
function wire(){
  document.addEventListener('submit',e=>{if(e.target.matches('.controls-form'))e.preventDefault();});
  document.addEventListener('input',e=>{if(e.target.matches('input[type=range][data-param]'))changeInput(e.target);if(e.target.matches('.reflection textarea'))notes[Number(e.target.id.split('-')[1])]=e.target.value;});
  document.addEventListener('change',e=>{if(e.target.matches('[data-param]')&&e.target.type!=='range')changeInput(e.target);});
  document.addEventListener('click',e=>{const reset=e.target.closest('[data-reset]'),exp=e.target.closest('[data-export]'),stage=e.target.closest('[data-stage]');if(reset){const n=Number(reset.dataset.reset);state[n]={...DEFAULTS[n]};const form=$(`form[data-case="${n}"]`);for(const input of form.querySelectorAll('[data-param]')){const v=state[n][input.dataset.param];if(input.type==='checkbox')input.checked=v;else input.value=v;}updateCase(n);}if(exp)exportCase(Number(exp.dataset.case),exp.dataset.export);if(stage){state[5].stage=Number(stage.dataset.stage);updateCase(5);$(`[data-stage="${state[5].stage}"]`).focus();}});
  $('#case-tabs').addEventListener('keydown',e=>{const current=index.modules.findIndex(m=>`tab-${m.id}`===document.activeElement.id);if(current<0)return;let next=current;if(e.key==='ArrowRight')next=(current+1)%5;else if(e.key==='ArrowLeft')next=(current+4)%5;else if(e.key==='Home')next=0;else if(e.key==='End')next=4;else return;e.preventDefault();const id=index.modules[next].id;history.replaceState(null,'',`#${id}`);selectTab(id,true);});
  window.addEventListener('hashchange',()=>{if(location.hash.startsWith('#case-'))selectTab(location.hash.slice(1));});
}
function changeInput(input){const n=Number(input.closest('form').dataset.case),key=input.dataset.param;let value;if(input.type==='checkbox')value=input.checked;else if(input.tagName==='SELECT')value=input.value;else{value=input.valueAsNumber;if(!Number.isFinite(value))return;value=Math.max(Number(input.min),Math.min(Number(input.max),value));}state[n][key]=value;for(const sibling of input.closest('form').querySelectorAll(`[data-param="${key}"]`)){if(sibling.type==='checkbox')sibling.checked=value;else sibling.value=value;}updateCase(n);}
function applyStaticCopy(){
 const copy=PAGE[getLanguage()];document.documentElement.lang=getLanguage();document.title=copy.pageTitle;
 document.querySelector('meta[name="description"]').content=copy.description;
 document.querySelectorAll('[data-copy]').forEach(node=>{node.innerHTML=copy[node.dataset.copy];});
 document.querySelectorAll('[data-copy-aria]').forEach(node=>{node.setAttribute('aria-label',copy[node.dataset.copyAria]);});
 $('#language').value=getLanguage();
}
function renderResource(target){
 const data=resources[target];if(!data)return;const items=data.items||data.books||data.entries||[];
 const title=target==='#books-catalogue'?'Ouvrages et prolongements':'Textes et repères pour le projet';
 const en=getLanguage()!=='fr',oldOpen=$(target).querySelector('details')?.open||false;$(target).replaceChildren();
 const section=document.createElement('details');section.className='catalogue-details';section.dataset.detailId=target.slice(1);section.open=oldOpen;
 const heading=document.createElement('summary');heading.textContent=t('{title} — {count} notices',{title:t(title),count:items.length});section.append(heading);
 if(LESSONS[getLanguage()]){
  const languageNote=document.createElement('p');
  languageNote.textContent=getLanguage()==='vi'?'Tài liệu tham khảo dưới đây bằng tiếng Anh.':'De volgende bronnen zijn in het Engels.';
  section.append(languageNote);
 }
 const noticeText=en?(data.notice_en||data.scope_en):(data.notice||data.scope);
 if(noticeText||data.as_of){const notice=document.createElement('p');notice.textContent=[noticeText,data.as_of?t('État des sources : {date}.',{date:new Intl.DateTimeFormat(getLocale(),{year:'numeric',month:'long',day:'numeric',timeZone:'UTC'}).format(new Date(data.as_of+'T12:00:00Z'))}):null].filter(Boolean).join(' ');section.append(notice);}
 const grid=document.createElement('div');grid.className='catalogue-grid';grid.lang=en?'en':'fr';
 for(const item of items){
  const card=document.createElement('article');card.className='catalogue-item';
  const h=document.createElement('h4');h.textContent=(en?item.title_en:null)||item.title||item.full_title||t('Ressource');card.append(h);
  const status=en?item.status_en:(item.status_fr||item.status);if(status){const badge=document.createElement('p');badge.className='resource-status';badge.textContent=status;card.append(badge);}
  const text=document.createElement('p');text.textContent=[item.year||item.publication_year,en?(item.description_en||item.relevance_en):(item.description||item.relevance_fr)].filter(Boolean).join(' · ');card.append(text);
  const provision=en?item.provision_en:item.provision;if(provision){const p=document.createElement('p');p.textContent=provision;card.append(p);}
  const question=en?item.question_en:item.question_fr;if(question){const p=document.createElement('p');p.textContent=question;card.append(p);}
  const links=[[item.url||item.public_url,'Source publique ↗'],[item.repository,'Code ↗'],[item.lab,'Laboratoire ↗']];
  const row=document.createElement('div');row.className='button-group';
  for(const [url,label] of links)if(typeof url==='string'&&/^https:\/\//.test(url)){const a=document.createElement('a');a.href=url;a.target='_blank';a.rel='noopener';a.textContent=t(label);a.className='button small';row.append(a);}
  if(!row.children.length){const unavailable=document.createElement('p');unavailable.textContent=t('Notice bibliographique ; aucun texte intégral public distribué ici.');card.append(unavailable);}
  card.append(row);grid.append(card);
 }
 section.append(grid);$(target).append(section);
}
async function optionalResources(path,target){try{const response=await fetch(path,{cache:'no-cache'});if(!response.ok)return;const data=await response.json();const items=data.items||data.books||data.entries||[];if(!Array.isArray(items)||!items.length)return;resources[target]=data;renderResource(target);}catch{/* Optional catalogues do not prevent the five simulations from running. */}}
function changeLanguage(language){
 if(language===getLanguage())return;
 const openDetails=new Set([...document.querySelectorAll('details[data-detail-id][open]')].map(e=>e.dataset.detailId));
 if(index)index.modules.forEach(m=>{notes[m.number]=$(`#note-${m.number}`)?.value||notes[m.number]||'';});
 const scrollY=window.scrollY;setLanguage(language);const url=new URL(location.href);url.searchParams.set('lang',getLanguage());history.replaceState(null,'',url);
 applyStaticCopy();if(index){buildPanels();selectTab(activeCase);Object.keys(resources).forEach(renderResource);document.querySelectorAll('details[data-detail-id]').forEach(e=>{e.open=openDetails.has(e.dataset.detailId);});}
 window.scrollTo({top:scrollY,behavior:'instant'});$('#language-status').textContent=t('La langue est maintenant le français. Vos paramètres et réponses sont conservés.');
}
function localizeError(message){
 if(getLanguage()==='fr')return message;
 if(LESSONS[getLanguage()]){
  const vi=getLanguage()==='vi';
  const rules=[
   ['doit être fini.', 'phải là số hữu hạn.', 'moet eindig zijn.'],
   ['doit être positif ou nul.', 'phải không âm.', 'moet niet-negatief zijn.'],
   ['doit être strictement positif.', 'phải lớn hơn 0.', 'moet positief zijn.'],
   ['doit être entre 0 et 100.', 'phải nằm trong khoảng 0 đến 100.', 'moet tussen 0 en 100 liggen.'],
   ['probabilité entre 0 et 1.', 'phải nằm trong khoảng 0 đến 1.', 'moet tussen 0 en 1 liggen.']
  ];
  for(const [suffix,viText,nlText] of rules)if(message.endsWith(suffix))return vi?'Giá trị '+viText:'De waarde '+nlText;
  if(message==='Au moins une fenêtre entière par personne.')return vi?'Cần ít nhất một cửa sổ đầy đủ mỗi người.':'Er is minstens één volledig venster per persoon nodig.';
  if(message==='Probabilité entre zéro et un.')return vi?'Xác suất phải nằm trong khoảng từ 0 đến 1.':'De kans moet tussen nul en één liggen.';
  return t(message);
 }
 const names={'Fréquence':'Frequency','Durée':'Duration','Échantillons par paquet':'Samples per packet','Perte':'Loss','Temps radio':'Radio time','Capacité':'Capacity','Dérive':'Drift','Effectif':'Population size','Prévalence':'Prevalence','Sensibilité':'Sensitivity','Spécificité':'Specificity','Décalage':'Shift','Réviseurs':'Reviewers','Durée de revue':'Review duration','Heures disponibles':'Available hours','Demandes':'Requests','Âge relatif':'Relative queue age','Borne délai':'Deadline bound','Audit':'Audit','Borne erreur':'Error bound','Qualité':'Quality','Âge mesure':'Measurement age','Score':'Score','Échantillons':'Samples','Période':'Period','Personnes':'People','Événements':'Events','Durée revue':'Review duration','Jours':'Days','Coût horaire':'Hourly cost','Heures':'Hours','Intégration':'Integration','Formation':'Training','Exploitation':'Operations','Capteur':'Sensor'};
 const patterns=[[' doit être fini.',' must be finite.'],[' doit être positif ou nul.',' must be non-negative.'],[' doit être strictement positif.',' must be strictly positive.'],[' doit être entre 0 et 100.',' must be between 0 and 100.']];
 for(const [fr,en] of patterns)if(message.endsWith(fr)){const name=message.slice(0,-fr.length);return (names[name]||name.replace('Effectif ','Population ').replace('Mise à jour ','Update '))+en;}
 if(message==='Au moins une fenêtre entière par personne.')return 'At least one whole window per person is required.';
 if(message==='Probabilité entre zéro et un.')return 'Probability must be between zero and one.';
 return message.replace(': probabilité entre 0 et 1.',': probability must be between 0 and 1.');
}
async function init(){
 setLanguage(new URLSearchParams(location.search).get('lang'));applyStaticCopy();
 $('#language').addEventListener('change',e=>changeLanguage(e.target.value));
 try{const response=await fetch('data/module_index.json');if(!response.ok)throw new Error(t('Les métadonnées du cours sont indisponibles.'));index=await response.json();for(const m of index.modules)state[m.number]={...DEFAULTS[m.number]};buildPanels();wire();selectTab(location.hash.slice(1));await Promise.allSettled([optionalResources('data/books_catalogue.json','#books-catalogue'),optionalResources('law/legal.json','#legal-content')]);}
 catch(error){$('#lab-panels').innerHTML=`<p class="error-box" role="alert">${esc(localizeError(error.message))} ${t('Ouvrez la page via un serveur HTTP ou GitHub Pages ; les fichiers locaux peuvent bloquer le chargement JSON.')}</p>`;}
}
init();

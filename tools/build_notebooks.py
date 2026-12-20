"""Create five self-contained, original French teaching notebooks."""
from pathlib import Path
import json
import nbformat as nbf

ROOT=Path(__file__).resolve().parents[1]
INDEX=json.loads((ROOT/'data/module_index.json').read_text())
AUTHOR='Kim Phuc Tran — ENSAIT–Université de Lille · GEMTEX'

def md(text): return nbf.v4.new_markdown_cell(text.strip())
def code(text): return nbf.v4.new_code_cell(text.strip())
def intro(n,purpose):
    m=INDEX['modules'][n-1]
    return md(f'''# Cas {n} — {m['title']}
## IoT et applications mobiles pour la santé intelligente

**[Master Management de l’intelligence artificielle en santé (MIAS) — Centrale Lille](https://centralelille.fr/formation/masters/master-mias/)**  
**[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) — ENSAIT – Université de Lille · GEMTEX**

**Objectif —** {purpose}  
**Durée —** {m['duration']} pour le parcours essentiel ; prolongement facultatif en fin de notebook.

### Démarrer en trois étapes

1. Dans Colab, choisir **Exécution → Tout exécuter** (un compte Google peut être demandé).
2. Lire le résultat initial, puis modifier une hypothèse dans la cellule **Paramètres**.
3. Réexécuter les cellules suivantes, répondre à la question et conserver les fichiers de sortie.

Le notebook est **autonome** : aucun import depuis GitHub, aucun téléchargement de données,
aucune clé API. NumPy, pandas, matplotlib et scikit-learn sont les bibliothèques usuelles de Colab.
Les exemples sont entièrement **synthétiques ou hypothétiques**. Ils ne constituent ni un outil
de diagnostic ni une preuve de performance clinique. N'introduisez aucune donnée de patient.

[Ouvrir la simulation du cas {n}]({INDEX['site_url']}#case-{n}) ·
[Voir les fichiers du cours](https://github.com/{INDEX['repository']})
''')

COMMON=code('''from pathlib import Path
import json
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

SEED = 42
plt.rcParams.update({'figure.dpi': 100, 'axes.spines.top': False,
                     'axes.spines.right': False, 'font.size': 10})
TEAL, AMBER, NAVY = '#086f74', '#b46c31', '#15394a'
print('Environnement prêt ; données construites localement, graine =', SEED)
''')

cells={}
cells[1]=[
intro(1,'Relier fréquence, volume, paquets perdus, dérive d’horloge et autonomie sous des hypothèses explicites.'),
md('''## 1. Le contrat d'acquisition

Une dérivation est stockée sur **16 bits**, soit deux octets par échantillon.
Le fil conducteur utilise des fenêtres nominales de 10 s et, lorsque nécessaire,
un pas de 5 s. Le calcul de volume ci-dessous porte sur le signal unique, sans
dupliquer les fenêtres recouvrantes.

**Avant d'exécuter :** combien de valeurs et d'octets obtient-on en 30 min à 500 Hz ?
Quelles métadonnées et dépenses énergétiques ce calcul ne compte-t-il pas ?'''),
COMMON,
md('''## 2. Paramètres à modifier

Les courants et la durée radio sont des hypothèses pédagogiques ; ce ne sont pas
les spécifications d'un capteur. Le « paquet » est un regroupement applicatif et
ne décrit pas toute la pile BLE. Les pertes sont indépendantes dans cette première expérience.'''),
code('''FS = 500                    # échantillons/s
DUREE_MIN = 30
BITS = 16
ECHANTILLONS_PAR_PAQUET = 50
PROBABILITE_PERTE = 0.05
RADIO_MS_PAR_PAQUET = 2.0
BATTERIE_MAH = 180.0
COURANT_ACTIF_MA = 8.0
COURANT_REPOS_MA = 0.02
DERIVE_PPM = 50.0

assert FS > 0 and DUREE_MIN > 0 and ECHANTILLONS_PAR_PAQUET > 0
assert 0 <= PROBABILITE_PERTE <= 1
assert RADIO_MS_PAR_PAQUET >= 0 and BATTERIE_MAH >= 0
'''),
md('''## 3. Faire les calculs avec leurs unités

Nombre de valeurs = fréquence × durée. Volume brut = valeurs × bits / 8.
La durée d'un paquet vaut nombre de valeurs / fréquence. Une dérive de 50 ppm
correspond à 50 microsecondes gagnées ou perdues par seconde ; nous affichons sa
valeur absolue cumulée, sans prétendre corriger une horloge réelle.'''),
code('''def calcul_acquisition(fs, minutes, samples_per_packet, radio_ms,
                       battery_mah, loss, clock_ppm):
    if fs <= 0 or minutes <= 0 or samples_per_packet <= 0:
        raise ValueError('Fréquence, durée et taille de paquet positives.')
    if not 0 <= loss <= 1 or radio_ms < 0 or battery_mah < 0:
        raise ValueError('Perte dans [0,1] et ressources non négatives.')
    seconds = minutes * 60
    samples = int(fs * seconds)
    packets = math.ceil(samples / samples_per_packet)
    demanded_duty = fs / samples_per_packet * radio_ms / 1000
    duty = min(1.0, demanded_duty)
    current = COURANT_REPOS_MA + (COURANT_ACTIF_MA - COURANT_REPOS_MA) * duty
    return {'echantillons': samples, 'volume_brut_octets': samples * BITS / 8,
            'debit_brut_bit_s': fs * BITS, 'paquets': packets,
            'duree_paquet_ms': samples_per_packet / fs * 1000,
            'couverture_attendue': 1 - loss,
            'secondes_absentes_attendues': seconds * loss,
            'part_radio_active': duty, 'calendrier_radio_sature': demanded_duty > 1,
            'courant_radio_moyen_mA': current,
            'autonomie_radio_ideale_h': battery_mah / current,
            'derive_absolue_ms': seconds * abs(clock_ppm) / 1000}

bilan = calcul_acquisition(FS, DUREE_MIN, ECHANTILLONS_PAR_PAQUET,
                          RADIO_MS_PAR_PAQUET, BATTERIE_MAH,
                          PROBABILITE_PERTE, DERIVE_PPM)
display(pd.Series(bilan, name='Valeur'))
reference = calcul_acquisition(500, 30, 50, 2, 180, .05, 50)
assert reference['echantillons'] == 900_000
assert reference['volume_brut_octets'] == 1_800_000
assert math.isclose(reference['courant_radio_moyen_mA'],
                    COURANT_REPOS_MA + (COURANT_ACTIF_MA-COURANT_REPOS_MA)*.02)
assert reference['derive_absolue_ms'] == 90
'''),
md('''## 4. Une absence doit rester visible

La somme de gaussiennes suivante dessine un signal ressemblant grossièrement à
un ECG. Elle n'est ni un modèle physiologique validé ni une donnée clinique.
Nous simulons seulement **3 s**, puis supprimons des paquets avec une graine fixe.
La couverture observée sur cet extrait peut différer de la couverture attendue.
Une valeur manquante est codée `NaN`, jamais remplacée par zéro.'''),
code('''def signal_synthetique(t):
    phase = np.mod(t, .86)
    def g(mu, sigma, amplitude):
        return amplitude * np.exp(-.5 * ((phase - mu) / sigma) ** 2)
    return (g(.15,.025,.12) + g(.29,.012,-.15) + g(.31,.009,1.05)
            + g(.34,.015,-.24) + g(.55,.055,.25) + .04*np.sin(2*np.pi*.3*t))

t = np.arange(int(FS * 3)) / FS
packet_id = np.arange(len(t)) // ECHANTILLONS_PAR_PAQUET
rng = np.random.default_rng(SEED)
lost_packets = rng.random(int(packet_id.max()) + 1) < PROBABILITE_PERTE
present = ~lost_packets[packet_id]
signal = signal_synthetique(t)
received = np.where(present, signal, np.nan)
extrait = pd.DataFrame({'temps_s': t, 'signal_synthetique': signal,
                       'present': present, 'signal_recu': received, 'paquet': packet_id})
print(f'Couverture de cet extrait : {present.mean():.1%}')
fig, ax = plt.subplots(figsize=(9, 3))
ax.plot(t, signal, color='#acbdbb', linewidth=1, label='Signal synthétique complet')
ax.plot(t, received, color=TEAL, linewidth=1.8, label='Valeurs reçues')
for packet in np.flatnonzero(lost_packets):
    start = packet * ECHANTILLONS_PAR_PAQUET / FS
    ax.axvspan(start, min(start + ECHANTILLONS_PAR_PAQUET / FS, 3), color=AMBER, alpha=.16)
ax.set(xlabel='Temps de mesure (s)', ylabel='Amplitude synthétique (u.a.)',
       title='Localiser les trous au lieu de fabriquer une mesure')
ax.legend(loc='upper right', fontsize=8); fig.tight_layout(); plt.show()
'''),
md('''## 5. Explorer le compromis énergie–fréquence

L'autonomie calculée concerne la radio seule. Le capteur, le microcontrôleur,
le stockage, les reprises de connexion et le vieillissement de batterie
modifieraient cette estimation. Un temps d'activité demandé supérieur à 100 %
rend le calendrier irréalisable ; plafonner le courant ne résout pas ce problème.'''),
code('''scenarios = []
for fs in (100, 250, 500, 1000):
    row = calcul_acquisition(fs, DUREE_MIN, ECHANTILLONS_PAR_PAQUET,
                            RADIO_MS_PAR_PAQUET, BATTERIE_MAH,
                            PROBABILITE_PERTE, DERIVE_PPM)
    scenarios.append({'fs_Hz': fs, 'volume_Mo': row['volume_brut_octets']/1e6,
                      'autonomie_ideale_h': row['autonomie_radio_ideale_h'],
                      'calendrier_sature': row['calendrier_radio_sature']})
comparaison = pd.DataFrame(scenarios)
display(comparaison)
fig, axes = plt.subplots(1, 2, figsize=(9, 3))
axes[0].plot(comparaison.fs_Hz, comparaison.volume_Mo, 'o-', color=TEAL)
axes[0].set(xlabel='Fréquence (Hz)', ylabel='Volume brut (Mo)')
axes[1].plot(comparaison.fs_Hz, comparaison.autonomie_ideale_h, 'o-', color=AMBER)
axes[1].set(xlabel='Fréquence (Hz)', ylabel='Autonomie radio idéale (h)')
fig.tight_layout(); plt.show()
assert calcul_acquisition(500, 30, 50, 2, 180, 1, 50)['couverture_attendue'] == 0
'''),
md('''## 6. Questions et corrigé

1. Pourquoi regrouper davantage de valeurs peut-il réduire la dépense radio dans ce modèle ?
2. Pourquoi 95 % de couverture ne garantit-il ni une fenêtre exploitable ni une information récente ?
3. Quelle mesure instrumentale faudrait-il ajouter avant de choisir une batterie ?

<details><summary>Afficher le corrigé concis</summary>

1. Le coût actif est fixé par paquet : davantage de valeurs par paquet réduit le nombre d'activations. Les limites de charge utile, latence, pertes et protocole complet restent à étudier.
2. Les absences peuvent se concentrer sur un événement utile, et le délai de réception n'est pas la complétude. Il faut conserver positions, identité et horodatages.
3. Mesurer un profil de courant sur le dispositif réel et le parcours de communication complet, avec variabilité, retransmissions et autres composants.

</details>'''),
md('''## 7. Exporter le scénario

Les fichiers apparaissent dans `sorties_cas_1`. Dans Colab, utiliser le panneau
**Fichiers** pour les télécharger. Ils contiennent uniquement des données synthétiques.'''),
code('''sorties = Path('sorties_cas_1'); sorties.mkdir(exist_ok=True)
extrait.to_csv(sorties/'extrait_synthetique.csv', index=False)
comparaison.to_csv(sorties/'compromis_frequence_energie.csv', index=False)
(sorties/'rapport.json').write_text(json.dumps({'nature':'Simulation pédagogique',
    'parametres':{'fs':FS,'minutes':DUREE_MIN,'perte':PROBABILITE_PERTE},
    'resultats':bilan}, ensure_ascii=False, indent=2), encoding='utf-8')
print('Exports :', ', '.join(p.name for p in sorties.iterdir()))
'''),
md('''### Prolongement facultatif

Remplacer les pertes indépendantes par une rafale de même durée totale. Comparer
la couverture et la plus longue interruption. Décrire ce que chaque indicateur
permet d'affirmer. Ne reconstruire aucune interprétation clinique à partir de ce signal.

**Lecture associée :** le chapitre capteurs et acquisition du cours. Les formules
de volume, courant moyen et dérive sont de l'arithmétique sous les hypothèses déclarées.''')]

cells[2]=[
intro(2,'Entraîner un petit classifieur sur des personnes fictives, séparer les groupes et interpréter prévalence, confusion et calibration.'),
md('''## 1. Quel est l'objet du test ?

Des fenêtres répétées d'une même personne partagent des caractéristiques.
Un partage aléatoire des fenêtres peut placer la même identité dans apprentissage
et test. Pour une question sur **de nouvelles personnes**, le test doit réserver
des personnes entières. Le jeu ci-dessous est inventé pour montrer ce mécanisme,
sans reproduire un article ni une base ECG.'''),
COMMON,
md('''## 2. Paramètres et jeu de données autonome

Nous créons 180 personnes, chacune avec 15 fenêtres. Six traits stables et une
mesure variable servent de caractéristiques. L'étiquette 0/1 est une classe
artificielle répétée par personne, sans signification médicale. Cette structure
rend possible une mémorisation de particularités individuelles.'''),
code('''from sklearn.model_selection import train_test_split, GroupShuffleSplit
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix, balanced_accuracy_score, brier_score_loss
from sklearn.calibration import calibration_curve

N_PERSONNES = 180
FENETRES_PAR_PERSONNE = 15
PREVALENCE = 0.01
SENSIBILITE = 0.90
SPECIFICITE = 0.95
SEUIL_MODELE = 0.5             # fixé avant le test ; pas ajusté sur ses résultats

rng = np.random.default_rng(SEED)
traits = rng.normal(size=(N_PERSONNES, 6))
probability = 1/(1+np.exp(-(.8*traits[:,0]-.4*traits[:,1]-.4)))
patient_label = rng.binomial(1, probability)
groups = np.repeat(np.arange(N_PERSONNES), FENETRES_PAR_PERSONNE)
y = np.repeat(patient_label, FENETRES_PAR_PERSONNE)
X_stable = np.repeat(traits, FENETRES_PAR_PERSONNE, axis=0) + rng.normal(0,.035,(len(y),6))
X_variable = (.5*y + rng.normal(size=len(y)))[:,None]
X = np.column_stack([X_stable, X_variable])
donnees = pd.DataFrame(X, columns=[f'trait_{i+1}' for i in range(6)]+['mesure_variable'])
donnees['personne'] = groups
donnees['classe_artificielle'] = y
print(f'{len(donnees)} fenêtres, {N_PERSONNES} personnes fictives.')
display(donnees.head())
'''),
md('''## 3. Comparer deux protocoles, avec le même modèle

Le modèle est une petite forêt aléatoire scikit-learn. Ses hyperparamètres sont
fixés avant le test. Le premier protocole partage des fenêtres ; le second
réserve 30 % des personnes. Les populations de test diffèrent : l'écart de
métrique illustre ce jeu construit, et n'est pas une estimation universelle du biais.'''),
code('''indices = np.arange(len(y))
train_window, test_window = train_test_split(indices, test_size=.3, random_state=SEED, stratify=y)
splitter = GroupShuffleSplit(n_splits=1, test_size=.3, random_state=SEED)
train_group, test_group = next(splitter.split(X, y, groups))
assert set(groups[train_group]).isdisjoint(set(groups[test_group]))

def evaluer(train, test):
    model = RandomForestClassifier(n_estimators=60, max_depth=8, min_samples_leaf=4,
                                   random_state=SEED, n_jobs=1)
    model.fit(X[train], y[train])
    score = model.predict_proba(X[test])[:,1]
    prediction = score >= SEUIL_MODELE
    tn, fp, fn, tp = confusion_matrix(y[test], prediction, labels=[0,1]).ravel()
    return model, score, {'personnes_test':len(np.unique(groups[test])),
        'personnes_partagees':len(set(groups[train]) & set(groups[test])),
        'balanced_accuracy':balanced_accuracy_score(y[test], prediction),
        'brier':brier_score_loss(y[test], score),
        'VP':int(tp),'FP':int(fp),'FN':int(fn),'VN':int(tn),
        'VPP':float(tp/(tp+fp)) if tp+fp else None}

modele_fenetres, scores_fenetres, bilan_fenetres = evaluer(train_window, test_window)
modele_personnes, scores_personnes, bilan_personnes = evaluer(train_group, test_group)
comparaison = pd.DataFrame({'Partage par fenêtres':bilan_fenetres,
                           'Partage par personnes':bilan_personnes}).T
display(comparaison)
print('Le résultat du test par personnes répond à une autre question de généralisation.')
'''),
md('''## 4. Lire confusion et calibration sur les personnes réservées

Le Brier est une erreur quadratique des probabilités. Le diagramme de calibration
compare une probabilité moyenne à une fréquence dans chaque groupe. Des points
proches de la diagonale sur un petit test ne prouvent pas une calibration en population.
Nous n'ajustons ni seuil ni calibrateur à partir de ce graphique.'''),
code('''prediction_group = scores_personnes >= SEUIL_MODELE
cm = confusion_matrix(y[test_group], prediction_group, labels=[0,1])
observed, announced = calibration_curve(y[test_group], scores_personnes, n_bins=5, strategy='quantile')
fig, axes = plt.subplots(1,2,figsize=(9,3.3))
axes[0].imshow(cm, cmap='Blues')
for i in range(2):
    for j in range(2): axes[0].text(j,i,str(cm[i,j]),ha='center',va='center',color=NAVY,fontsize=15)
axes[0].set(xticks=[0,1],yticks=[0,1],xlabel='Classe prédite',ylabel='Classe artificielle réelle',title='Personnes réservées')
axes[1].plot([0,1],[0,1],'--',color='#8a9e9d',label='Égalité')
axes[1].plot(announced,observed,'o-',color=TEAL,label='Groupes du test')
axes[1].set(xlim=(0,1),ylim=(0,1),xlabel='Probabilité moyenne annoncée',ylabel='Fréquence observée',title='Calibration descriptive')
axes[1].legend(fontsize=8);fig.tight_layout();plt.show()
'''),
md('''## 5. Prévalence et VPP : un calcul distinct

Les paramètres ci-dessous sont **supposés**, et ne sont pas les métriques du
modèle entraîné. Pour N observations, les effectifs attendus sont :
VP = N × prévalence × sensibilité et FP = N × (1 − prévalence) × (1 − spécificité).
La VPP vaut VP / (VP + FP) si ce dénominateur est positif.'''),
code('''def confusion_attendue(n, prevalence, sensibilite, specificite):
    if n < 0 or not all(0<=q<=1 for q in (prevalence,sensibilite,specificite)):
        raise ValueError('Effectif non négatif et probabilités dans [0,1].')
    vp=n*prevalence*sensibilite; fn=n*prevalence*(1-sensibilite)
    fp=n*(1-prevalence)*(1-specificite); vn=n*(1-prevalence)*specificite
    return {'VP':vp,'FN':fn,'FP':fp,'VN':vn,'VPP':vp/(vp+fp) if vp+fp>0 else None}

display(pd.DataFrame([{'prevalence':p,**confusion_attendue(10000,p,SENSIBILITE,SPECIFICITE)}
                      for p in (PREVALENCE,.10)]))
prevalences=np.linspace(0,.5,101)
vpp=[confusion_attendue(10000,p,SENSIBILITE,SPECIFICITE)['VPP'] for p in prevalences]
fig,ax=plt.subplots(figsize=(7,3))
ax.plot(prevalences,vpp,color=TEAL)
ax.set(xlabel='Prévalence hypothétique',ylabel='Valeur prédictive positive',ylim=(0,1),
       title='Sensibilité et spécificité conservées dans le calcul')
fig.tight_layout();plt.show()
assert math.isclose(confusion_attendue(10000,.01,.9,.95)['VPP'], .15384615384615385)
assert confusion_attendue(10000,0,.9,1)['VPP'] is None
'''),
md('''## 6. Le chevauchement peut être presque certain

Si une personne fournit m fenêtres et que chaque fenêtre est affectée indépendamment
à l'apprentissage avec probabilité p, la probabilité de retrouver cette personne
dans les deux ensembles est 1 − pᵐ − (1−p)ᵐ. L'indépendance concerne l'affectation,
pas les signaux ni les observations répétées.'''),
code('''def probabilite_chevauchement(m,p):
    if m<1 or int(m)!=m or not 0<=p<=1: raise ValueError('m entier positif, p dans [0,1].')
    return 1-p**m-(1-p)**m
print(f'20 fenêtres, p=0,8 : {probabilite_chevauchement(20,.8):.3%}')
assert probabilite_chevauchement(1,.8) < 1e-12
assert probabilite_chevauchement(20,1) == 0
'''),
md('''## 7. Questions et corrigé

1. Pourquoi le partage par fenêtres répond-il mal à la question « nouvelle personne » ?
2. Une VPP faible prouve-t-elle une faible sensibilité ?
3. Peut-on choisir le meilleur seuil en regardant le test réservé, puis annoncer sa performance sur ce même test ?

<details><summary>Afficher le corrigé concis</summary>

1. La même identité et ses caractéristiques peuvent être présentes dans les deux ensembles. Le test doit refléter l'unité de généralisation visée.
2. Non. La VPP dépend aussi de la spécificité et de la prévalence. Les dénominateurs sont différents.
3. Ce choix utilise le test comme validation. Il faut réserver un ensemble supplémentaire, et conserver les personnes séparées à chaque étape.

</details>'''),
code('''sorties=Path('sorties_cas_2');sorties.mkdir(exist_ok=True)
donnees.to_csv(sorties/'personnes_fictives.csv',index=False)
comparaison.to_csv(sorties/'comparaison_protocoles.csv')
pd.DataFrame({'personne':groups[test_group],'classe_reelle':y[test_group],
              'score':scores_personnes}).to_csv(sorties/'test_personnes_reservees.csv',index=False)
(sorties/'rapport.json').write_text(json.dumps({'nature':'Jeu construit, sans performance clinique',
    'graine':SEED,'partage_fenetres':bilan_fenetres,'partage_personnes':bilan_personnes},
    ensure_ascii=False,indent=2),encoding='utf-8')
print('Exports disponibles dans',sorties)
'''),
md('''### Prolongement facultatif et lectures

Modifier le nombre de fenêtres, la variabilité des traits et le nombre de personnes.
Préenregistrer l'hypothèse avant de comparer. Pour l'incertitude d'une métrique,
rééchantillonner des **personnes entières**, pas des fenêtres indépendantes.

- [Scikit-learn — GroupShuffleSplit et validation par groupes](https://scikit-learn.org/stable/modules/cross_validation.html#group-shuffle-split).
- [Scikit-learn — Calibration des probabilités](https://scikit-learn.org/stable/modules/calibration.html).
- [Guo et al., On Calibration of Modern Neural Networks, 2017](https://proceedings.mlr.press/v70/guo17a.html).

Ce petit modèle scikit-learn n'est pas une réplication des architectures de recherche du cours.''')]

cells[3]=[
intro(3,'Examiner la qualité, la preuve, l’autorité et la capacité avant de proposer une revue humaine.'),
md('''## 1. Un score élevé ne crée pas une action admissible

Dans HCLM, l'action doit être sûre selon le contrat, autorisée et réalisable.
La preuve doit conserver ses conditions d'interprétation. Nous transposons ces
objets dans un cas de revue d'une fenêtre ECG fictive ; aucune action clinique
n'est calculée. Le rôle clinique habilité garde sa décision et ses alternatives.

**Question initiale :** si la mesure est ancienne et le réviseur indisponible,
que change un score synthétique de 98 % ?'''),
COMMON,
md('''## 2. Paramètres du contrat pédagogique

Le contrat exige au moins 95 % d'échantillons disponibles et une mesure âgée
de 120 s au plus. Les limites de charge et d'audit sont inventées pour l'exercice.
Les bornes de risque sont fournies ; ce programme ne les estime pas.'''),
code('''parametres = {
    'qualite':1.0, 'age_mesure_s':30, 'preuve_applicable':True,
    'autorite_clinique':True, 'reviseurs_joignables':2,
    'heures_par_reviseur':4.0, 'minutes_par_revue':3.0,
    'arrivees_hautes_par_jour':200.0, 'score_synthetique':.98,
    'age_relatif_max':.5, 'borne_risque_delai':.02,
    'n_audit':200, 'borne_erreur_revue':.03
}
limites = {'charge_max':.9,'age_relatif_max':1.0,'risque_delai_max':.05,
           'n_audit_min':100,'erreur_revue_max':.05}
print('Toutes les valeurs sont des hypothèses de cours.')
'''),
md('''## 3. Six conditions pour une déférence possible

Déférer signifie proposer une revue à une personne **habilitée, joignable et
capable de répondre dans le contrat**. Une moyenne de charge ne suffit pas :
âge, risque de retard et qualité auditée doivent aussi être examinés.
Une capacité nulle ferme la porte ; le rapport n'est pas remplacé par zéro.'''),
code('''def evaluer_contrat(p, limites):
    if p['minutes_par_revue']<=0: raise ValueError('Durée de revue positive.')
    if min(p['reviseurs_joignables'],p['heures_par_reviseur'],p['arrivees_hautes_par_jour'])<0:
        raise ValueError('Capacités et demandes non négatives.')
    capacite=p['reviseurs_joignables']*p['heures_par_reviseur']*60/p['minutes_par_revue']
    charge=p['arrivees_hautes_par_jour']/capacite if capacite>0 else None
    tests={
      'Personne habilitée et joignable':p['autorite_clinique'] and p['reviseurs_joignables']>=1,
      'Charge admissible':charge is not None and charge<=limites['charge_max'],
      'Âge dans la file admissible':p['age_relatif_max']<=limites['age_relatif_max'],
      'Risque de délai admissible':p['borne_risque_delai']<=limites['risque_delai_max'],
      'Audit suffisant':p['n_audit']>=limites['n_audit_min'],
      'Erreur de revue admissible':p['borne_erreur_revue']<=limites['erreur_revue_max']}
    mesure=p['qualite']>=.95 and p['age_mesure_s']<=120
    preuve=bool(p['preuve_applicable'])
    deference=all(tests.values())
    return {'capacite_par_jour':capacite,'rapport_charge':charge,'tests_deference':tests,
            'mesure_applicable':mesure,'preuve_applicable':preuve,
            'deference_possible':deference,'proposition_de_revue':mesure and preuve and deference,
            'decision_de_soin_produite':False}

bilan=evaluer_contrat(parametres,limites)
display(pd.Series(bilan['tests_deference'],name='Condition satisfaite'))
print(json.dumps({k:v for k,v in bilan.items() if k!='tests_deference'},ensure_ascii=False,indent=2))
assert not bilan['decision_de_soin_produite']
'''),
md('''## 4. Comparer des modes de défaillance

Nous changeons une hypothèse à la fois. Avec trois réviseurs, la capacité moyenne
atteint 240 revues/j et le rapport de charge 200/240. Une preuve périmée ou
l'absence d'autorité restent des conditions distinctes, même lorsque ce rapport
satisfait sa limite.'''),
code('''scenarios={
 'Base : capacité insuffisante':parametres,
 'Trois réviseurs disponibles':{**parametres,'reviseurs_joignables':3},
 'Score porté à 100 %':{**parametres,'score_synthetique':1.0},
 'Mesure ancienne':{**parametres,'reviseurs_joignables':3,'age_mesure_s':300},
 'Preuve périmée':{**parametres,'reviseurs_joignables':3,'preuve_applicable':False},
 'Autorité absente':{**parametres,'reviseurs_joignables':3,'autorite_clinique':False},
 'Aucun réviseur':{**parametres,'reviseurs_joignables':0}}
resultats={nom:evaluer_contrat(p,limites) for nom,p in scenarios.items()}
table=pd.DataFrame({nom:{k:r[k] for k in ['capacite_par_jour','rapport_charge','mesure_applicable',
               'preuve_applicable','deference_possible','proposition_de_revue']}
                   for nom,r in resultats.items()}).T
display(table)
assert resultats['Score porté à 100 %']['proposition_de_revue']==bilan['proposition_de_revue']
assert resultats['Aucun réviseur']['rapport_charge'] is None
assert not resultats['Autorité absente']['proposition_de_revue']
'''),
md('''## 5. Visualiser les portes, conserver les motifs

Chaque case représente une condition, pas un score de conformité à moyenner.
Une bonne valeur dans une colonne ne compense pas une condition manquante ailleurs.
La décision et sa raison doivent rester traçables.'''),
code('''colonnes=['mesure_applicable','preuve_applicable','deference_possible','proposition_de_revue']
matrix=np.array([[int(r[c]) for c in colonnes] for r in resultats.values()])
from matplotlib.colors import ListedColormap
fig,ax=plt.subplots(figsize=(8,4.2))
ax.imshow(matrix,cmap=ListedColormap(['#f6dfd1','#b9ddd1']),vmin=0,vmax=1,aspect='auto')
for i in range(matrix.shape[0]):
    for j in range(matrix.shape[1]):ax.text(j,i,'Oui' if matrix[i,j] else 'Non',ha='center',va='center',color=NAVY)
ax.set(xticks=range(4),xticklabels=['Mesure','Preuve','Déférence','Revue proposée'],
       yticks=range(len(resultats)),yticklabels=list(resultats),title='Les conditions restent séparées')
fig.tight_layout();plt.show()
'''),
md('''## 6. L'intersection des actions admissibles

Le programme reçoit les trois ensembles comme **hypothèses**. Il ne prouve pas
leur sûreté clinique. Dans notre cas, l'historique reste conservable alors que
la revue ne peut pas être exécutée. Si aucune action n'est admissible, une
procédure de protection séparément validée est nécessaire ; « arrêter » n'est
pas une solution universellement sûre.'''),
code('''def intersection_actions(sures,autorisees,executables):
    return sorted(set(sures)&set(autorisees)&set(executables))

actions=intersection_actions(['conserver_historique','proposer_revue'],
                            ['conserver_historique','proposer_revue'],
                            ['conserver_historique'])
vide=intersection_actions(['proposer_revue'],['proposer_revue'],[])
print('Actions conservées :',actions)
print('Ensemble vide :',vide,'→ procédure de protection séparément validée.')
assert actions==['conserver_historique'] and vide==[]
'''),
md('''## 7. Questions et corrigé

1. Pourquoi augmenter le score ne rouvre-t-il aucune porte ?
2. Une personne habilitée mais surchargée constitue-t-elle une alternative effective ?
3. Quels éléments faut-il enregistrer avant une reprise ?

<details><summary>Afficher le corrigé concis</summary>

1. Le score n'est ni une preuve de validité hors domaine, ni une habilitation, ni du temps disponible. Son interprétation appartient à un contrat de preuve.
2. La déférence exige aussi capacité, délai et qualité ; une alternative inexécutable ne constitue pas un contrôle réel.
3. La règle engagée, les conditions échouées, l'identité/version/temps de la mesure, le mode, l'acteur, la réponse exécutée et son effet vérifié. La reprise demande des preuves actuelles et une autorité compétente.

</details>'''),
code('''sorties=Path('sorties_cas_3');sorties.mkdir(exist_ok=True)
table.to_csv(sorties/'scenarios_hclm.csv')
(sorties/'rapport.json').write_text(json.dumps({'nature':'Contrats pédagogiques, sans décision de soin',
    'parametres':parametres,'limites':limites,'scenarios':resultats},
    ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
print('Exports disponibles dans',sorties)
'''),
md('''### Prolongement facultatif et source

Décrire un registre de capacité avec les unités, la population, la date de
renouvellement et la personne responsable. Proposer un protocole pour estimer
la borne de dépassement du délai ; ne la confondre pas avec le simple rapport de charge.

**Source du cadre :** Kim Phuc Tran, *Human-Centered Learning Mechanics: Control,
Calibration and Governed Action for Industrial AI Decision Systems*, cadre présenté
dans le cours. Les six tests et l'intersection sont adaptés pédagogiquement ;
les seuils et leur transposition en santé exigent une validation propre au projet.''')]

cells[4]=[
intro(4,'Calculer une agrégation à trois centres et contrôler quatre conditions locales d’une Observation FHIR R4.'),
md('''## 1. Deux objets à distinguer

Une **mise à jour de modèle** n'est pas une mesure de patient. Nous étudions
séparément une coordonnée de modèle fictive et un message de mesure synthétique.
La fédération choisit une population contributrice ; FHIR décrit le sens et
le contexte des données échangées.'''),
COMMON,
md('''## 2. Paramètres de trois centres

Tous partent du même modèle. Les effectifs comptent des personnes uniques ;
l'objectif local doit être cohérent avec cette unité. Les mises à jour sont
choisies pour l'arithmétique, sans entraînement fédéré ni précision clinique.'''),
code('''centres=pd.DataFrame({'centre':['A','B','C'],'personnes':[100,300,600],
                      'mise_a_jour':[.02,.04,-.01],'participe':[True,True,True]})
def agreger(table):
    if (table.personnes<0).any(): raise ValueError('Effectifs non négatifs.')
    result=table.copy()
    total=result.loc[result.participe,'personnes'].sum()
    result['poids']=np.where(result.participe,result.personnes/total,0) if total>0 else 0.0
    result['contribution']=result.poids*result.mise_a_jour
    active=result.loc[result.participe & (result.personnes>0),'mise_a_jour']
    return result, float(result.contribution.sum()) if total>0 else None, float(active.mean()) if len(active) else None

table,ponderee,egale=agreger(centres)
display(table)
print('Moyenne pondérée :',ponderee,'; moyenne égale des centres :',egale)
reference_centres=pd.DataFrame({'centre':['A','B','C'],'personnes':[100,300,600],
                               'mise_a_jour':[.02,.04,-.01],'participe':[True,True,True]})
assert math.isclose(agreger(reference_centres)[1],.008)
'''),
md('''## 3. Retirer un centre change les poids

Lorsque C est absent, A et B reçoivent les poids 0,25 et 0,75. La participation
fait partie du protocole à décrire. Si aucun centre avec effectif positif ne
participe, la moyenne n'est pas définie : zéro serait une information fabriquée.'''),
code('''sans_c=centres.copy();sans_c.loc[sans_c.centre=='C','participe']=False
table_sans_c,ponderee_sans_c,_=agreger(sans_c)
sans_personne=centres.copy();sans_personne['participe']=False
_,vide,_=agreger(sans_personne)
print('Sans C :',ponderee_sans_c,'; sans participants :',vide)
reference_sans_c=reference_centres.copy();reference_sans_c.loc[2,'participe']=False
assert math.isclose(agreger(reference_sans_c)[1],.035) and vide is None
fig,axes=plt.subplots(1,2,figsize=(9,3))
axes[0].bar(table.centre,table.poids,color=TEAL);axes[0].set(ylabel='Poids par personne',title='Les trois centres')
axes[1].bar(table.centre,table.contribution,color=[TEAL,TEAL,AMBER]);axes[1].axhline(0,color='#879d9c',linewidth=1)
axes[1].set(ylabel='Poids × mise à jour',title='Contributions à une coordonnée')
fig.tight_layout();plt.show()
'''),
md('''## 4. Construire une Observation synthétique

Le contrat local exige 5 000 valeurs, une période de 2 ms et l'unité UCUM mV.
La fenêtre nominale dure 10 s ; l'écart entre le premier et le dernier échantillon
vaut 9,998 s. Les identifiants sont fictifs et leurs ressources Patient/Device ne
sont pas fournies. Le code `example.org` est réservé au cours.

**Paramètres à modifier :** `N_VALEURS`, `PERIODE_MS`, `UNITE`, `AJOUTER_ABSENCE`.'''),
code('''N_VALEURS=5000
PERIODE_MS=2.0
UNITE='mV'
AJOUTER_ABSENCE=False

t=np.arange(N_VALEURS)*PERIODE_MS/1000
signal=.8*np.sin(2*np.pi*1.2*t)  # sinusoïde de démonstration ; aucune physiologie revendiquée
observation={
 'resourceType':'Observation','id':'ecg-demo-001','status':'final',
 'code':{'coding':[{'system':'https://example.org/cours-mias','code':'ecg-demo',
                    'display':'Signal pédagogique synthétique'}]},
 'subject':{'reference':'Patient/participant-demo'},
 'device':{'reference':'Device/capteur-demo'},
 'effectivePeriod':{'start':'2027-01-13T08:30:00+01:00','end':'2027-01-13T08:30:10+01:00'},
 'issued':'2027-01-13T08:30:11+01:00',
 'valueSampledData':{'origin':{'value':0,'unit':UNITE,'system':'http://unitsofmeasure.org','code':UNITE},
                     'period':PERIODE_MS,'dimensions':1,'data':' '.join(f'{v:.4f}' for v in signal)}}
if AJOUTER_ABSENCE:
    observation['dataAbsentReason']={'coding':[{'system':'http://terminology.hl7.org/CodeSystem/data-absent-reason','code':'unknown'}]}
print('Ressource :',observation['resourceType'],'; identifiant :',observation['id'])
print('Durée nominale :',N_VALEURS*PERIODE_MS/1000,'s ; premier au dernier :',
      max(0,N_VALEURS-1)*PERIODE_MS/1000,'s')
'''),
md('''## 5. Un contrôle local a une portée limitée

Les trois premiers tests appartiennent à notre contrat d'acquisition. Le quatrième
reprend l'invariant FHIR R4 **obs-6** : `dataAbsentReason` ne coexiste pas avec
`value[x]` au même niveau. Une Observation partielle peut respecter FHIR tout en
échouant à un contrat local exigeant une fenêtre complète.

Ces quatre tests ne remplacent ni un validateur FHIR R4, ni les profils,
terminologies, références, autorisations ou contrôles de qualité du projet.'''),
code('''def verifier_localement(obs):
    sd=obs.get('valueSampledData',{})
    values=sd.get('data','').split()
    return {'5000 valeurs attendues':len(values)==5000,
            'Période de 2 ms':sd.get('period')==2,
            'Unité mV du contrat':sd.get('origin',{}).get('code')=='mV',
            'obs-6 valeur sans raison d’absence':not ('dataAbsentReason' in obs and any(k.startswith('value') for k in obs))}

controle=verifier_localement(observation)
display(pd.Series(controle,name='Condition satisfaite'))
from copy import deepcopy
contradictoire=deepcopy(observation)
contradictoire['dataAbsentReason']={'text':'Absence ajoutée pour l’exercice'}
assert not verifier_localement(contradictoire)['obs-6 valeur sans raison d’absence']
print('Le test détecte la contradiction ; il ne valide pas toute la ressource.')
'''),
md('''## 6. Conserver une provenance intelligible

Une provenance relie la ressource à son origine et à l'activité qui l'a produite.
Elle ne vaut pas preuve de justesse, et un journal ne confère pas d'autorisation.
L'exemple décrit seulement le générateur pédagogique et sa graine.'''),
code('''provenance={'resourceType':'Provenance','target':[{'reference':'Observation/ecg-demo-001'}],
            'recorded':'2027-01-13T08:30:11+01:00',
            'agent':[{'who':{'display':'Générateur pédagogique local'}}],
            'entity':[{'role':'source','what':{'display':'Sinusoïde synthétique ; paramètres du notebook'}}]}
display(pd.DataFrame({'champ':['id','subject','device','effectivePeriod','issued'],
                      'rôle':['identité de la ressource','sujet fictif','appareil fictif',
                              'temps de mesure','temps de publication']}))
'''),
md('''## 7. Questions et corrigé

1. La moyenne égale des centres et la moyenne par personne représentent-elles le même objectif ?
2. Une fédération prouve-t-elle la confidentialité des mises à jour ?
3. Corriger l'étiquette visible d'une unité suffit-il à corriger la valeur ?

<details><summary>Afficher le corrigé concis</summary>

1. Elles attribuent des poids différents ; ce choix doit correspondre à l'objectif déclaré.
2. Non. Les garanties dépendent des informations échangées, du modèle de menace et des protections retenues. Ce notebook ne fournit aucun protocole de confidentialité.
3. Non. Il faut retrouver la grandeur réellement calculée, l'échelle et la conversion ; préserver l'ancienne version et documenter la correction.

</details>'''),
code('''sorties=Path('sorties_cas_4');sorties.mkdir(exist_ok=True)
table.to_csv(sorties/'centres_et_contributions.csv',index=False)
for nom,objet in [('observation.json',observation),('provenance.json',provenance),
                   ('controle_local.json',{'nature':'Contrôle local partiel','resultats':controle})]:
    (sorties/nom).write_text(json.dumps(objet,ensure_ascii=False,indent=2),encoding='utf-8')
print('Exports disponibles dans',sorties)
'''),
md('''### Prolongement facultatif et lectures

Ajouter un identifiant d'événement stable, deux versions contradictoires et une
règle de résolution documentée. Ne jamais fabriquer une nouvelle mesure lors
d'une simple retransmission. Écrire les limites précises du contrôle local.

- [McMahan et al., 2017 — Federated Averaging](https://proceedings.mlr.press/v54/mcmahan17a.html).
- [HL7, Observation FHIR R4 — définitions et contraintes](https://hl7.org/fhir/R4/observation-definitions.html).
- [HL7, SampledData FHIR R4](https://hl7.org/fhir/R4/datatypes.html#SampledData).
- [HL7, Provenance FHIR R4](https://hl7.org/fhir/R4/provenance.html).
- [Raza, Tran, Koehl & Li, 2022 — ECG fédéré et explicabilité](https://www.hooklee.com/Papers/KBS2022.pdf).

Les calculs de ce notebook ne reproduisent pas l'entraînement ou les performances de ces travaux.''')]

cells[5]=[
intro(5,'Chiffrer les ressources de première année, examiner la capacité réelle et choisir une preuve d’évaluation adaptée au parcours.'),
md('''## 1. Le pilote comme organisation du travail

Un événement à revoir exige du temps, une compétence et une disposition tracée.
Le nombre d'événements n'est pas nécessairement le nombre de patients ni celui
des fenêtres. Les prix et volumes suivants sont **hypothétiques**. Nous chiffrons
les ressources requises, sans prétendre démontrer bénéfice clinique, rentabilité
ou disponibilité effective des professionnels.'''),
COMMON,
md('''## 2. Paramètres

Le scénario de base comprend 100 personnes, deux événements quotidiens par
personne, trois minutes par revue et 250 jours. Deux professionnels consacrent
chacun quatre heures par jour. Les 49 000 € hors revue regroupent intégration,
formation, exploitation fixe et capteurs, sans double comptage des revues.'''),
code('''parametres={'personnes':100,'evenements_par_personne_jour':2,
 'minutes_par_revue':3,'jours':250,'cout_horaire':45,
 'reviseurs':2,'heures_par_reviseur':4,
 'integration':20000,'formation':5000,'exploitation_fixe':12000,'cout_capteur':120}
'''),
md('''## 3. Chiffrer le travail requis, puis la capacité

Heures requises/jour = personnes × événements × minutes / 60.
Le coût de revue porte sur **tout le travail nécessaire**, même si l'effectif
disponible ne peut pas l'exécuter. Multiplier seulement les heures disponibles
par le coût horaire masquerait le déficit.'''),
code('''def cout_capacite(p):
    if any(v<0 for v in p.values()) or p['minutes_par_revue']<=0 or p['jours']<=0:
        raise ValueError('Ressources non négatives ; durée de revue et horizon positifs.')
    arrivees=p['personnes']*p['evenements_par_personne_jour']
    travail=arrivees*p['minutes_par_revue']/60
    disponible=p['reviseurs']*p['heures_par_reviseur']
    capacite=disponible*60/p['minutes_par_revue']
    deficit=max(0,travail-disponible)
    heures_annuelles=travail*p['jours']
    revues=heures_annuelles*p['cout_horaire']
    autres=p['integration']+p['formation']+p['exploitation_fixe']+p['personnes']*p['cout_capteur']
    return {'revues_demandees_jour':arrivees,'travail_requis_h_jour':travail,
      'disponible_h_jour':disponible,'capacite_revues_jour':capacite,
      'deficit_h_jour':deficit,'deficit_h_an':deficit*p['jours'],
      'heures_requises_an':heures_annuelles,'cout_revue_requise':revues,
      'autres_ressources_an1':autres,'total_an1':revues+autres,
      'rapport_charge':travail/disponible if disponible>0 else None}

base=cout_capacite(parametres)
variante=cout_capacite({**parametres,'evenements_par_personne_jour':3})
comparaison=pd.DataFrame({'Deux événements':base,'Trois événements':variante}).T
display(comparaison)
reference_p={'personnes':100,'evenements_par_personne_jour':2,'minutes_par_revue':3,
 'jours':250,'cout_horaire':45,'reviseurs':2,'heures_par_reviseur':4,
 'integration':20000,'formation':5000,'exploitation_fixe':12000,'cout_capteur':120}
assert cout_capacite(reference_p)['total_an1']==161500
assert cout_capacite({**reference_p,'evenements_par_personne_jour':3})['total_an1']==217750
assert cout_capacite({**parametres,'reviseurs':0})['rapport_charge'] is None
'''),
md('''## 4. Où sont les ressources ?

Un coût économique du temps n'est pas nécessairement une dépense additionnelle.
Si les professionnels existent déjà, leur affectation peut déplacer d'autres
tâches. Inversement, inscrire le coût dans un budget ne garantit pas le recrutement
ou la compétence au moment nécessaire.'''),
code('''couts=pd.Series({'Revues requises':base['cout_revue_requise'],
 'Intégration':parametres['integration'],'Formation':parametres['formation'],
 'Exploitation fixe':parametres['exploitation_fixe'],
 'Capteurs':parametres['personnes']*parametres['cout_capteur']})
fig,ax=plt.subplots(figsize=(8,3))
ax.barh(couts.index,couts.values/1000,color=TEAL)
ax.set(xlabel='Milliers d’euros, première année',title='Ressources pédagogiques requises')
ax.invert_yaxis();fig.tight_layout();plt.show()
print('Total des postes :',couts.sum(),'€')
'''),
md('''## 5. Une file déterministe pour voir le déficit

La file initiale est vide. Chaque jour, les arrivées et la capacité sont
constantes ; tous les cas consomment la même durée et aucun autre traitement
n'est possible. Ce modèle de bilan ne prédit pas les délais d'un service réel.
Il montre pourquoi une surcharge persistante ne disparaît pas avec une interface.'''),
code('''def simuler_file(arrivees,capacite,jours=30):
    if min(arrivees,capacite,jours)<0:raise ValueError('Quantités non négatives.')
    attente=0.0;rows=[{'jour':0,'attente':attente}]
    for jour in range(1,jours+1):
        attente=max(0,attente+arrivees-capacite)
        rows.append({'jour':jour,'attente':attente})
    return pd.DataFrame(rows)

file_base=simuler_file(base['revues_demandees_jour'],base['capacite_revues_jour'])
file_variante=simuler_file(variante['revues_demandees_jour'],variante['capacite_revues_jour'])
fig,ax=plt.subplots(figsize=(8,3))
ax.plot(file_base.jour,file_base.attente,color=TEAL,label='Deux événements/personne/jour')
ax.plot(file_variante.jour,file_variante.attente,color=AMBER,label='Trois événements/personne/jour')
ax.set(xlabel='Jours d’activité',ylabel='Dossiers en attente',title='Une charge persistante s’accumule')
ax.legend(fontsize=8);fig.tight_layout();plt.show()
assert simuler_file(200,160,5).loc[5,'attente']==200
assert simuler_file(100,160).attente.max()==0
'''),
md('''## 6. Choisir la preuve selon la conclusion

Les étapes ci-dessous ne forment ni un calendrier juridique ni une autorisation
automatique. Elles distinguent des questions : le transport fonctionne-t-il ?
Le score mesure-t-il ce qui est annoncé ? Le parcours et les résultats des
personnes sont-ils améliorés ? La surveillance permet-elle une intervention effective ?'''),
code('''preuves=pd.DataFrame([
 ('Chaîne technique','Pertes, doublons, identité, reprise','Test de bout en bout avec défaillances définies'),
 ('Validation analytique','Personnes externes, référence, calibration','Protocole réservé, unités statistiques et incertitude'),
 ('Observation prospective','Données manquantes, délai et charge','Parcours observé et critères définis avant l’étude'),
 ('Effet sur le parcours','Erreurs, temps, recours, équité, résultat revendiqué','Comparateur et plan d’analyse adaptés'),
 ('Suivi en usage','Incidents, dérive, capacité et effets des corrections','Responsables, seuils motivés, récupération et revue des versions')],
 columns=['Question','Objets à mesurer','Preuve à construire'])
display(preuves)
print('Le calcul de coût ne fournit aucune des preuves cliniques de ce tableau.')
'''),
md('''## 7. Questions et corrigé

1. Quel est le déficit quotidien au scénario de base et au scénario à trois événements ?
2. Supprimer des alertes réduit-il nécessairement le coût sans dégrader le service ?
3. Quel résultat autoriserait à annoncer un bénéfice clinique ?

<details><summary>Afficher le corrigé concis</summary>

1. 40 revues/j, soit 2 h/j, puis 140 revues/j, soit 7 h/j. À 250 jours : 500 et 1 750 h.
2. Le volume baisse, mais la politique de sélection change. Il faut mesurer les cas écartés, les erreurs, les délais et leurs effets avant de compter une économie.
3. Une étude adaptée à la destination, avec comparateur, critères, population et analyse justifiés. Ni une courbe de coût ni une bonne AUC ne suffit.

</details>'''),
code('''sorties=Path('sorties_cas_5');sorties.mkdir(exist_ok=True)
comparaison.to_csv(sorties/'couts_et_capacites.csv')
file_base.to_csv(sorties/'file_scenario_base.csv',index=False)
preuves.to_csv(sorties/'plan_de_preuves.csv',index=False)
(sorties/'rapport.json').write_text(json.dumps({'nature':'Ressources hypothétiques, sans tarif de marché',
    'parametres':parametres,'base':base,'trois_evenements':variante},
    ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8')
print('Exports disponibles dans',sorties)
'''),
md('''### Prolongement facultatif et lectures

Proposer une analyse de sensibilité sur durée de revue, taux d'événements,
disponibilité et horizon. Ajouter un scénario d'absence et une demande en rafale.
Décrire ce qui reste nécessaire pour estimer la distribution des délais.

- [NICE — Evidence standards framework for digital health technologies](https://www.nice.org.uk/what-nice-does/digital-health/evidence-standards-framework-esf-for-digital-health-technologies) : repère méthodologique britannique, sans statut de règle française.
- [IMDRF — Software as a Medical Device: Clinical Evaluation](https://www.imdrf.org/documents/software-medical-device-samd-clinical-evaluation).
- [Vasey et al., DECIDE-AI, 2022](https://www.nature.com/articles/s41591-022-01772-9) : présentation des évaluations cliniques précoces.
- [Programme du master MIAS](https://centralelille.fr/formation/masters/master-mias/).

Pour les textes applicables au projet réel, consulter les repères vérifiés fournis dans le cours ; ce notebook n'attribue aucune qualification réglementaire.''')]

for n,content in cells.items():
    module=INDEX['modules'][n-1]
    notebook=nbf.v4.new_notebook(cells=content)
    notebook.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},
       'language_info':{'name':'python','version':'3.10'},
       'colab':{'name':Path(module['notebook']).name,'provenance':[]},
       'course':{'title':INDEX['course'],'module':n,'author':INDEX['author'],
                 'license':'CC-BY-4.0 text; MIT code','synthetic_only':True}}
    nbf.validate(notebook)
    path=ROOT/module['notebook'];path.parent.mkdir(exist_ok=True)
    nbf.write(notebook,path)
    print(path.name,len(content),'cells',sum(c.cell_type=='code' for c in content),'code')

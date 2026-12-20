"""Build the English, self-contained companions without editing French sources.

Calculations, parameter values, internal identifiers and machine-readable keys
stay unchanged. Only learning text, comments and presentation labels change.
"""
from pathlib import Path
import ast
import copy
import io
import json
import tokenize
import nbformat
import pprint

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks" / "en"
OUT.mkdir(parents=True, exist_ok=True)

TITLES = {
 1: "From a sensor to a usable measurement",
 2: "Performance depends on the population",
 3: "HCLM: an action must remain admissible",
 4: "Share a model, preserve the meaning of the data",
 5: "A pilot needs resources and evidence",
}


OBJECTIVES = {
 1: "Connect sampling rate, data volume, lost packets, clock drift and battery life under explicit assumptions.",
 2: "Train a small classifier on fictional people, keep groups separate, and interpret prevalence, confusion and calibration.",
 3: "Examine measurement quality, evidence, authority and capacity before proposing human review.",
 4: "Calculate aggregation across three sites and check four local conditions in a FHIR R4 Observation.",
 5: "Estimate first-year resources, examine actual capacity and choose evaluation evidence suited to the care pathway.",
}
DURATIONS = {1:20,2:25,3:20,4:25,5:20}

def opening(n):
    return f"""# Case {n} — {TITLES[n]}
## IoT and Mobile Applications for Smart Healthcare

**[Master Management de l’intelligence artificielle en santé (MIAS) — Centrale Lille](https://centralelille.fr/formation/masters/master-mias/)**  
Management of Artificial Intelligence in Healthcare — multidisciplinary master's programme.  
**[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran) — ENSAIT – Université de Lille · GEMTEX**

**Objective —** {OBJECTIVES[n]}  
**Duration —** {DURATIONS[n]} minutes for the core activity; an optional extension appears at the end.

### Start in three steps

1. In Colab, select **Runtime → Run all**. You may be asked to sign in to a Google account.
2. Read the initial result, then change one assumption in the **Parameters** cell.
3. Rerun the following cells, answer the question and keep the output files.

This notebook is **self-contained**: it imports no course code from GitHub,
downloads no dataset and needs no API key. NumPy, pandas, matplotlib and
scikit-learn are standard Colab libraries. Every example is **synthetic or
hypothetical**. None is a diagnostic tool or evidence of clinical performance.
Do not enter patient data.

The Python parameter names and export schema identifiers are shared with the
French version so that scenarios can be compared directly. Their meanings are
explained in English; the displayed results use English labels.

[Open the Case {n} simulation](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=en#case-{n}) ·
[Browse the course files](https://github.com/kimphuctran/iot-applications-mobiles-sante-centrale-lille) ·
[Instructor's academic profile](https://sites.google.com/view/kim-phuc-tran)
"""

MD = {
1: {
1: """## 1. The acquisition contract

One ECG lead is stored using **16 bits**, or two bytes per sample. Our running
example uses nominal 10-second windows and, where needed, a 5-second stride.
The volume calculation below concerns the original signal, without duplicating
samples that belong to overlapping windows.

**Before running:** how many values and bytes are produced in 30 minutes at
500 Hz? Which metadata and energy costs are absent from this calculation?
""",
3: """## 2. Parameters to change

The current values and radio activity duration are teaching assumptions, not
sensor specifications. A “packet” is an application-level batch; it does not
describe the complete BLE protocol stack. Packet losses are independent in
this first experiment.

FS is the sampling rate; DUREE_MIN is the recording duration. BITS is the stored
bit depth, ECHANTILLONS_PAR_PAQUET the batch size and PROBABILITE_PERTE the loss
probability. The remaining parameters specify radio time, battery capacity,
active and idle current, and clock drift.
""",
5: """## 3. Calculate quantities with their units

Number of samples = sampling rate × duration. Raw volume = samples × bits / 8.
A packet's duration is its sample count divided by the sampling rate.
A drift of 50 ppm corresponds to gaining or losing 50 microseconds per second.
We display the accumulated absolute drift; this is not a correction method for
a real clock.
""",
7: """## 4. Missing data must remain visible

The sum of Gaussian curves below produces a waveform that only roughly
resembles an ECG. It is neither a validated physiological model nor clinical
data. We simulate only **3 seconds**, then remove packets using a fixed random
seed. Observed coverage in this short excerpt can differ from expected coverage.
A missing value is represented by **NaN**, never replaced by zero.
""",
9: """## 5. Explore the energy–sampling-rate trade-off

The battery-life estimate concerns the radio alone. The sensor, microcontroller,
storage, reconnections and battery ageing would change it. If the requested
activity exceeds 100%, the schedule is infeasible. Capping the estimated
current does not solve that scheduling problem.
""",
11: """## 6. Questions and worked answers

1. Why can putting more samples in each packet reduce radio energy in this model?
2. Why does 95% coverage guarantee neither a usable window nor fresh information?
3. Which instrumental measurement is needed before choosing a battery?

<details><summary>Show the concise answers</summary>

1. Active time is fixed per packet, so larger batches require fewer activations. Payload limits, latency, losses and the complete protocol still need to be examined.
2. Missing samples may coincide with an important event, while reception delay is different from completeness. Preserve missing-data positions, identity and timestamps.
3. Measure a current profile on the real device across the complete communication path, including variability, retransmissions and the other components.

</details>
""",
12: """## 7. Export the scenario

Files are written to **outputs_case_1**. In Colab, use the **Files** panel to
download them. They contain only synthetic data. Machine-readable field names
remain shared with the French notebook.
""",
14: """### Optional extension

Replace independent losses with a burst of the same total duration. Compare
coverage and the longest interruption. Explain what each indicator can support.
Do not infer a clinical interpretation from this waveform.

**Related reading:** the course chapter on sensors and acquisition. The volume,
average-current and drift formulas are arithmetic under the stated assumptions.
""",
},
2: {
1: """## 1. What is the test meant to assess?

Repeated windows from the same person share characteristics. A random split of
windows may place the same identity in training and testing. If the question
concerns **new people**, the test must hold out entire people. The invented
dataset below illustrates this mechanism; it reproduces neither a research
paper nor an ECG database.
""",
3: """## 2. Parameters and a self-contained dataset

We create 180 fictional people, each contributing 15 windows. Six stable traits
and one varying measurement are used as features. A person's artificial binary
label is repeated across their windows and has no medical meaning. This design
allows a classifier to memorise individual characteristics.

N_PERSONNES is the number of people; FENETRES_PAR_PERSONNE is the number of
windows per person. PREVALENCE, SENSIBILITE and SPECIFICITE belong to the separate
prevalence calculation. SEUIL_MODELE is the model's decision threshold.
""",
5: """## 3. Compare two protocols using the same model

The model is a small scikit-learn random forest. Its hyperparameters are fixed
before testing. The first protocol splits windows; the second holds out 30% of
the people. The test populations differ: the metric gap illustrates this
constructed dataset and is not a universal estimate of leakage bias.
""",
7: """## 4. Read confusion and calibration for held-out people

The Brier score is the mean squared error of predicted probabilities.
A calibration plot compares the average predicted probability with the
observed frequency within each bin. Points near the diagonal in a small test
do not establish population-level calibration. We fit neither a decision
threshold nor a calibrator using this plot.
""",
9: """## 5. Prevalence and PPV: a separate calculation

The quantities below are **assumed**, not measured performance of the trained
model. For N observations, expected counts are:

TP = N × prevalence × sensitivity.  
FP = N × (1 − prevalence) × (1 − specificity).

Positive predictive value, PPV, is TP / (TP + FP) when the denominator is
positive. TP and TN are true positives and true negatives; FP and FN are false
positives and false negatives. The internal keys VP, VN and VPP are retained
for compatibility with the French version; displayed labels use TP, TN and PPV.
""",
11: """## 6. Identity overlap can be almost certain

Suppose a person contributes m windows and each window is independently assigned
to training with probability p. The probability that this person appears in
both sets is 1 − pᵐ − (1−p)ᵐ. The independence assumption concerns the assignments,
not the signals or repeated observations.
""",
13: """## 7. Questions and worked answers

1. Why is a window-level split poorly suited to the “new person” question?
2. Does low PPV demonstrate low sensitivity?
3. Can we choose the best threshold by inspecting the held-out test and then report its performance on that same test?

<details><summary>Show the concise answers</summary>

1. The same identity and its characteristics may appear in both sets. The test must reflect the intended unit of generalisation.
2. No. PPV also depends on specificity and prevalence. The denominators differ.
3. That choice uses the test as validation data. Reserve an additional dataset and keep people separate at every stage.

</details>
""",
15: """### Optional extension and reading

Change the number of windows, variability of stable traits and number of people.
Record your hypothesis before comparing results. To quantify metric uncertainty,
resample **whole people**, not independent windows.

- [Scikit-learn — GroupShuffleSplit and group-based validation](https://scikit-learn.org/stable/modules/cross_validation.html#group-shuffle-split).
- [Scikit-learn — Probability calibration](https://scikit-learn.org/stable/modules/calibration.html).
- [Guo et al., On Calibration of Modern Neural Networks, 2017](https://proceedings.mlr.press/v70/guo17a.html).

This small scikit-learn model is not a replication of the research architectures
discussed in the course. Exports are written to **outputs_case_2**, using the
shared machine-readable schema.
""",
},
3: {
1: """## 1. A high score does not create an admissible action

In HCLM, an action must be safe under the stated contract, authorised and
executable. Evidence must retain the conditions under which it can be
interpreted. We adapt these concepts to the review of a fictional ECG window;
the programme calculates no clinical action. An authorised clinical
professional retains their decision and meaningful alternatives.

**Opening question:** if the measurement is old and the reviewer unavailable,
what does a synthetic score of 98% change?
""",
3: """## 2. Parameters of the teaching contract

The contract requires at least 95% of samples to be available and the measurement
to be at most 120 seconds old. Workload and audit limits are invented for this
exercise. Risk bounds are supplied; the programme does not estimate them.

The parameter dictionary covers measurement coverage and age; applicable
evidence and clinical authority; reachable reviewers, their daily hours and
review duration; the upper assumed daily arrival count; a synthetic score;
relative queue age; delay-risk and review-error bounds; and audit sample size.
The limit dictionary defines the admissible workload and the corresponding
age, risk and audit conditions.
""",
5: """## 3. Six conditions for possible deferral

To defer means proposing review to a person who is **authorised, reachable and
able to respond within the contract**. Average workload alone is insufficient:
queue age, delay risk and audited review quality also need examination.
Zero capacity closes the gate; the workload ratio is not replaced by zero.
""",
7: """## 4. Compare failure modes

We change one assumption at a time. With three reviewers, average capacity
reaches 240 reviews per day and the workload ratio is 200/240. Expired evidence
and missing authority remain separate conditions even when the workload ratio
meets its limit.
""",
9: """## 5. Visualise gates and retain the reasons

Each cell represents a condition, not a compliance score to average.
A good value in one column cannot compensate for a failed condition elsewhere.
The decision and its reason must remain traceable.
""",
11: """## 6. The intersection of admissible actions

The programme receives the three sets as **assumptions**. It does not establish
their clinical safety. In this example, history can still be retained while
review cannot be performed. If no action is admissible, a separately validated
protective procedure is needed; “stop” is not a universally safe solution.
""",
13: """## 7. Questions and worked answers

1. Why does increasing the score reopen no gate?
2. Is an authorised but overloaded professional an effective alternative?
3. Which items must be recorded before recovery?

<details><summary>Show the concise answers</summary>

1. A score supplies neither evidence of validity outside its domain, nor authority, nor available time. Its interpretation belongs to an evidence contract.
2. Deferral also requires capacity, timeliness and review quality. An alternative that cannot be executed does not provide meaningful control.
3. Record the active rule, failed conditions, measurement identity/version/time, deployment mode, actor, executed response and verified effect. Recovery requires current evidence and competent authority.

</details>
""",
15: """### Optional extension and source

Describe a capacity register containing units, population, renewal date and
responsible person. Propose a protocol for estimating the bound on exceeding
the delay limit; distinguish that bound from the simple workload ratio.

**Framework source:** Kim Phuc Tran, *Human-Centered Learning Mechanics: Control,
Calibration and Governed Action for Industrial AI Decision Systems*, the
framework adopted for this course. The six tests and set intersection are
teaching adaptations. The thresholds and their transfer to healthcare require
project-specific validation; they are not a clinical or regulatory standard.

Exports are written to **outputs_case_3**, using the shared machine-readable schema.
""",
},
4: {
1: """## 1. Distinguish two objects

A **model update** is not a patient measurement. We separately examine one
fictional model coordinate and a synthetic measurement message. Federation
selects a contributing population; FHIR describes the meaning and context of
exchanged data.
""",
3: """## 2. Parameters for three sites

All sites start from the same model. Counts represent unique people; the local
objective should use a consistent statistical unit. Updates are chosen for the
arithmetic exercise, without federated training or a claim of clinical accuracy.

In the table, centre identifies the site, personnes is its participant count,
mise_a_jour its update and participe its participation flag.
""",
5: """## 3. Removing a site changes the weights

When C is absent, A and B receive weights 0.25 and 0.75. Participation is part of
the protocol to document. If no participating site has a positive participant
count, the average is undefined: reporting zero would fabricate information.
""",
7: """## 4. Build a synthetic Observation

The local contract requires 5,000 values, a 2 ms sampling period and the UCUM
unit mV. The nominal window is 10 seconds long; the time between the first and
last sample is 9.998 seconds. Identifiers are fictional and the referenced
Patient and Device resources are not provided. The example.org coding system
is used only for this course.

**Parameters to change:** N_VALEURS (sample count), PERIODE_MS (period),
UNITE (unit) and AJOUTER_ABSENCE (add an absence reason).
""",
9: """## 5. A local check has a limited scope

The first three checks belong to our acquisition contract. The fourth implements
FHIR R4 invariant **obs-6**: dataAbsentReason must not coexist with value[x] at
the same level. A partial Observation may comply with FHIR while failing a
local contract that requires a complete window.

These four checks replace neither a FHIR R4 validator nor the project's
profiles, terminology, references, authorisations or data-quality controls.
""",
11: """## 6. Keep provenance understandable

Provenance connects a resource to its origin and the activity that produced it.
It does not prove correctness, and a log does not confer authority.
This example describes only the teaching generator and its parameters.
""",
13: """## 7. Questions and worked answers

1. Do an equal average across sites and a person-weighted average represent the same objective?
2. Does federation establish the confidentiality of model updates?
3. Is correcting a unit's displayed label enough to correct its value?

<details><summary>Show the concise answers</summary>

1. They assign different weights. The choice should match the stated objective.
2. No. Guarantees depend on the exchanged information, threat model and protections. This notebook supplies no privacy protocol.
3. No. Establish the quantity actually calculated, its scale and the required conversion; retain the earlier version and document the correction.

</details>
""",
15: """### Optional extension and reading

Add a stable event identifier, two conflicting versions and a documented
resolution rule. A retransmission must never fabricate a new measurement.
State the precise limits of the local checks.

- [McMahan et al., 2017 — Federated Averaging](https://proceedings.mlr.press/v54/mcmahan17a.html).
- [HL7, FHIR R4 Observation — definitions and constraints](https://hl7.org/fhir/R4/observation-definitions.html).
- [HL7, FHIR R4 SampledData](https://hl7.org/fhir/R4/datatypes.html#SampledData).
- [HL7, FHIR R4 Provenance](https://hl7.org/fhir/R4/provenance.html).
- [Raza, Tran, Koehl & Li, 2022 — Federated ECG analysis and explainability](https://www.hooklee.com/Papers/KBS2022.pdf).

The calculations here reproduce neither the training nor the reported
performance of those studies. Exports are written to **outputs_case_4**, using
the shared machine-readable schema.
""",
},
5: {
1: """## 1. A pilot is also a work organisation

An event requiring review consumes time, requires competence and needs a
documented disposition. Event counts are not necessarily patient counts or
window counts. The following prices and volumes are **hypothetical**. We
estimate required resources without claiming clinical benefit, financial
profitability or actual professional availability.
""",
3: """## 2. Parameters

The baseline has 100 people, two daily events per person, three minutes per
review and 250 working days. Two professionals each contribute four hours per
day. The €49,000 outside review covers integration, training, fixed operations
and sensors, without counting reviews twice.

The parameter dictionary specifies people, events per person per day, minutes
per review, working days, hourly cost, reviewer count, hours per reviewer,
integration, training, fixed operations and cost per sensor.
""",
5: """## 3. Estimate required work, then available capacity

Required hours per day = people × events per person per day × minutes / 60.
Review cost covers **all necessary work**, even if available staff cannot
perform it. Multiplying only available hours by hourly cost would conceal
the shortfall.
""",
7: """## 4. Where are the resources?

The economic cost of staff time is not necessarily additional spending.
If staff are already employed, allocating them may displace other tasks.
Conversely, including a cost in a budget guarantees neither recruitment nor
the necessary competence at the required time.
""",
9: """## 5. Use a deterministic queue to expose the shortfall

The initial queue is empty. Daily arrivals and capacity are constant; every
case takes the same time and no alternative processing is possible. This
balance model does not predict delays in a real service. It shows why
persistent overload does not disappear through interface design.
""",
11: """## 6. Choose evidence to match the conclusion

The stages below are neither a legal timetable nor automatic authorisation.
They separate questions: does the data path work? Does the score measure what
is claimed? Are people's care pathways and outcomes improved? Does monitoring
allow effective intervention?
""",
13: """## 7. Questions and worked answers

1. What is the daily shortfall at baseline and with three events per person?
2. Does suppressing alerts necessarily reduce cost without degrading the service?
3. Which result would support a claim of clinical benefit?

<details><summary>Show the concise answers</summary>

1. The shortfalls are 40 reviews/day, or 2 hours/day, then 140 reviews/day, or 7 hours/day. Over 250 days: 500 and 1,750 hours.
2. Volume decreases, but the selection policy changes. Measure excluded cases, errors, delays and their effects before counting a saving.
3. A study suited to the intended purpose, with a justified comparator, outcomes, population and analysis. Neither a cost curve nor a high AUC is sufficient.

</details>
""",
15: """### Optional extension and reading

Propose a sensitivity analysis for review duration, event rate, availability
and planning horizon. Add reviewer absence and a burst of arrivals. Explain
what remains necessary to estimate the distribution of delays.

- [NICE — Evidence standards framework for digital health technologies](https://www.nice.org.uk/what-nice-does/digital-health/evidence-standards-framework-esf-for-digital-health-technologies): a UK methodological reference, not a French rule.
- [IMDRF — Software as a Medical Device: Clinical Evaluation](https://www.imdrf.org/documents/software-medical-device-samd-clinical-evaluation).
- [Vasey et al., DECIDE-AI, 2022](https://www.nature.com/articles/s41591-022-01772-9): reporting early clinical evaluations.
- [Official MIAS master's programme](https://centralelille.fr/formation/masters/master-mias/).

For rules applicable to a real project, consult the verified references in the
course. This notebook assigns no regulatory classification. Exports are written
to **outputs_case_5**, using the shared machine-readable schema.
""",
},
}


# Natural-language text only. Stable data keys and parameter identifiers are
# translated for presentation by LABELS, without changing calculation objects.
TEXT = {
'Environnement prêt ; données construites localement, graine =':'Environment ready; data generated locally, seed =',
'Fréquence, durée et taille de paquet positives.':'Sampling rate, duration and packet size must be positive.',
'Perte dans [0,1] et ressources non négatives.':'Loss probability must be in [0,1]; resources must be non-negative.',
'Valeur':'Value',
'Couverture de cet extrait : ':'Coverage in this excerpt: ',
'Signal synthétique complet':'Complete synthetic waveform',
'Valeurs reçues':'Received values',
'Temps de mesure (s)':'Measurement time (s)',
'Amplitude synthétique (u.a.)':'Synthetic amplitude (a.u.)',
'Localiser les trous au lieu de fabriquer une mesure':'Locate gaps instead of inventing a measurement',
'Fréquence (Hz)':'Sampling rate (Hz)',
'Volume brut (Mo)':'Raw volume (MB)',
'Autonomie radio idéale (h)':'Ideal radio-only battery life (h)',
'Exports :':'Exports:',
'Simulation pédagogique':'Teaching simulation',
' fenêtres, ':' windows, ',
' personnes fictives.':' fictional people.',
'Le résultat du test par personnes répond à une autre question de généralisation.':'The person-level test answers a different generalisation question.',
'Partage par fenêtres':'Window-level split',
'Partage par personnes':'Person-level split',
'Classe prédite':'Predicted class',
'Classe artificielle réelle':'True artificial class',
'Personnes réservées':'Held-out people',
'Égalité':'Equality',
'Groupes du test':'Test bins',
'Probabilité moyenne annoncée':'Mean predicted probability',
'Fréquence observée':'Observed frequency',
'Calibration descriptive':'Descriptive calibration',
'Prévalence hypothétique':'Hypothetical prevalence',
'Valeur prédictive positive':'Positive predictive value',
'Sensibilité et spécificité conservées dans le calcul':'Sensitivity and specificity held constant',
'Effectif non négatif et probabilités dans [0,1].':'Count must be non-negative and probabilities in [0,1].',
'20 fenêtres, p=0,8 : ':'20 windows, p=0.8: ',
'm entier positif, p dans [0,1].':'m must be a positive integer; p must be in [0,1].',
'Exports disponibles dans':'Exports available in',
'Jeu construit, sans performance clinique':'Constructed dataset; no claim of clinical performance',
'Toutes les valeurs sont des hypothèses de cours.':'Every value is a teaching assumption.',
'Personne habilitée et joignable':'Authorised and reachable person',
'Charge admissible':'Admissible workload',
'Âge dans la file admissible':'Admissible queue age',
'Risque de délai admissible':'Admissible delay risk',
'Audit suffisant':'Sufficient audit sample',
'Erreur de revue admissible':'Admissible review error',
'Durée de revue positive.':'Review duration must be positive.',
'Capacités et demandes non négatives.':'Capacity and demand must be non-negative.',
'Condition satisfaite':'Condition met',
'Base : capacité insuffisante':'Baseline: insufficient capacity',
'Trois réviseurs disponibles':'Three available reviewers',
'Score porté à 100 %':'Score increased to 100%',
'Mesure ancienne':'Old measurement',
'Preuve périmée':'Expired evidence',
'Autorité absente':'No authority',
'Aucun réviseur':'No reviewer',
'Les conditions restent séparées':'The conditions remain separate',
'Mesure':'Measurement',
'Preuve':'Evidence',
'Déférence':'Deferral',
'Revue proposée':'Review proposed',
'Oui':'Yes',
'Non':'No',
'Actions conservées :':'Retained actions:',
'Ensemble vide :':'Empty set:',
'→ procédure de protection séparément validée.':'→ a separately validated protective procedure is required.',
'Contrats pédagogiques, sans décision de soin':'Teaching contracts; no care decision produced',
'Moyenne pondérée :':'Weighted average:',
'; moyenne égale des centres :':'; equal-site average:',
'Effectifs non négatifs.':'Participant counts must be non-negative.',
'Sans C :':'Without C:',
'; sans participants :':'; with no participants:',
'Poids par personne':'Participant-based weight',
'Les trois centres':'All three sites',
'Poids × mise à jour':'Weight × update',
'Contributions à une coordonnée':'Contributions to one coordinate',
'Ressource :':'Resource:',
'; identifiant :':'; identifier:',
'Durée nominale :':'Nominal duration:',
's ; premier au dernier :':'s; first to last sample:',
'Signal pédagogique synthétique':'Synthetic teaching signal',
'Absence ajoutée pour l’exercice':'Absence reason added for the exercise',
'Le test détecte la contradiction ; il ne valide pas toute la ressource.':'The check detects the contradiction; it does not validate the whole resource.',
'5000 valeurs attendues':'5000 values expected',
'Période de 2 ms':'2 ms sampling period',
'Unité mV du contrat':'Contract unit: mV',
'obs-6 valeur sans raison d’absence':'obs-6: value without an absence reason',
'Générateur pédagogique local':'Local teaching generator',
'Sinusoïde synthétique ; paramètres du notebook':'Synthetic sinusoid; notebook parameters',
'identité de la ressource':'resource identity',
'sujet fictif':'fictional subject',
'appareil fictif':'fictional device',
'temps de mesure':'measurement time',
'temps de publication':'publication time',
'Contrôle local partiel':'Partial local check',
'Ressources non négatives ; durée de revue et horizon positifs.':'Resources must be non-negative; review duration and horizon must be positive.',
'Deux événements':'Two events',
'Trois événements':'Three events',
'Total des postes :':'Sum of cost items:',
'Revues requises':'Required reviews',
'Intégration':'Integration',
'Formation':'Training',
'Exploitation fixe':'Fixed operations',
'Capteurs':'Sensors',
'Milliers d’euros, première année':'Thousands of euros, first year',
'Ressources pédagogiques requises':'Required resources in the teaching scenario',
'Deux événements/personne/jour':'Two events/person/day',
'Trois événements/personne/jour':'Three events/person/day',
'Jours d’activité':'Working days',
'Dossiers en attente':'Cases waiting',
'Une charge persistante s’accumule':'Persistent overload accumulates',
'Quantités non négatives.':'Quantities must be non-negative.',
'Le calcul de coût ne fournit aucune des preuves cliniques de ce tableau.':'The cost calculation supplies none of the clinical evidence in this table.',
'Chaîne technique':'Technical data path',
'Pertes, doublons, identité, reprise':'Losses, duplicates, identity, recovery',
'Test de bout en bout avec défaillances définies':'End-to-end testing with specified failures',
'Validation analytique':'Analytical validation',
'Personnes externes, référence, calibration':'External people, reference standard, calibration',
'Protocole réservé, unités statistiques et incertitude':'Held-out protocol, statistical units and uncertainty',
'Observation prospective':'Prospective observation',
'Données manquantes, délai et charge':'Missing data, delay and workload',
'Parcours observé et critères définis avant l’étude':'Observed pathway and criteria defined before the study',
'Effet sur le parcours':'Effect on the care pathway',
'Erreurs, temps, recours, équité, résultat revendiqué':'Errors, time, escalation, equity, claimed outcome',
'Comparateur et plan d’analyse adaptés':'Appropriate comparator and analysis plan',
'Suivi en usage':'Monitoring during use',
'Incidents, dérive, capacité et effets des corrections':'Incidents, drift, capacity and effects of corrections',
'Responsables, seuils motivés, récupération et revue des versions':'Accountable roles, justified thresholds, recovery and version review',
'Objets à mesurer':'What to measure',
'Preuve à construire':'Evidence to obtain',
'Ressources hypothétiques, sans tarif de marché':'Hypothetical resources; not market prices',
}
for n in range(1,6):
    TEXT[f'sorties_cas_{n}'] = f'outputs_case_{n}'

COMMENTS = {
'# échantillons/s':'# samples/s',
'# fixé avant le test ; pas ajusté sur ses résultats':'# fixed before testing; not adjusted using test results',
'# sinusoïde de démonstration ; aucune physiologie revendiquée':'# demonstration sinusoid; no physiological model is claimed',
}

LABELS = {
'echantillons':'Samples',
'volume_brut_octets':'Raw volume (bytes)',
'debit_brut_bit_s':'Raw data rate (bit/s)',
'paquets':'Packets',
'duree_paquet_ms':'Packet duration (ms)',
'couverture_attendue':'Expected coverage',
'secondes_absentes_attendues':'Expected missing time (s)',
'part_radio_active':'Radio duty cycle',
'calendrier_radio_sature':'Radio schedule saturated',
'courant_radio_moyen_mA':'Average radio current (mA)',
'autonomie_radio_ideale_h':'Ideal radio-only battery life (h)',
'derive_absolue_ms':'Absolute clock drift (ms)',
'temps_s':'Time (s)',
'signal_synthetique':'Synthetic signal',
'present':'Present',
'signal_recu':'Received signal',
'paquet':'Packet',
'fs_Hz':'Sampling rate (Hz)',
'volume_Mo':'Raw volume (MB)',
'autonomie_ideale_h':'Ideal battery life (h)',
'calendrier_sature':'Schedule saturated',
'personne':'Person',
'classe_artificielle':'Artificial class',
'mesure_variable':'Varying measurement',
'personnes_test':'Test people',
'personnes_partagees':'People shared across sets',
'balanced_accuracy':'Balanced accuracy',
'brier':'Brier score',
'VP':'TP','FP':'FP','FN':'FN','VN':'TN','VPP':'PPV',
'prevalence':'Prevalence',
'classe_reelle':'True class',
'score':'Score',
'qualite':'Available-sample fraction',
'age_mesure_s':'Measurement age (s)',
'preuve_applicable':'Applicable evidence',
'autorite_clinique':'Clinical authority',
'reviseurs_joignables':'Reachable reviewers',
'heures_par_reviseur':'Hours per reviewer',
'minutes_par_revue':'Minutes per review',
'arrivees_hautes_par_jour':'Assumed upper daily arrivals',
'score_synthetique':'Synthetic score',
'age_relatif_max':'Maximum relative queue age',
'borne_risque_delai':'Delay-risk bound',
'n_audit':'Audit sample size',
'borne_erreur_revue':'Review-error bound',
'charge_max':'Maximum workload ratio',
'risque_delai_max':'Maximum delay risk',
'n_audit_min':'Minimum audit sample size',
'erreur_revue_max':'Maximum review error',
'capacite_par_jour':'Capacity/day',
'rapport_charge':'Workload ratio',
'tests_deference':'Deferral conditions',
'mesure_applicable':'Usable measurement',
'deference_possible':'Deferral possible',
'proposition_de_revue':'Review proposed',
'decision_de_soin_produite':'Care decision produced',
'conserver_historique':'retain_history',
'proposer_revue':'propose_review',
'centre':'Site',
'personnes':'People',
'mise_a_jour':'Update',
'participe':'Participating',
'poids':'Weight',
'contribution':'Contribution',
'champ':'Field',
'rôle':'Meaning',
'revues_demandees_jour':'Reviews required/day',
'travail_requis_h_jour':'Required work (h/day)',
'disponible_h_jour':'Available time (h/day)',
'capacite_revues_jour':'Review capacity/day',
'deficit_h_jour':'Shortfall (h/day)',
'deficit_h_an':'Shortfall (h/year)',
'heures_requises_an':'Required hours/year',
'cout_revue_requise':'Required review cost',
'autres_ressources_an1':'Other first-year resources',
'total_an1':'First-year total',
'jour':'Day',
'attente':'Waiting',
}

def translate_code(source):
    result=[]
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        value=token.string
        if token.type==tokenize.STRING:
            try:
                literal=ast.literal_eval(value)
            except (ValueError,SyntaxError):
                # F-strings keep every expression and format specification.
                for old,new in TEXT.items():
                    value=value.replace(old,new)
            else:
                if isinstance(literal,str) and literal in TEXT:
                    value=repr(TEXT[literal])
        elif token.type==getattr(tokenize,'FSTRING_MIDDLE',None):
            value=TEXT.get(value,value)
        elif token.type==tokenize.COMMENT:
            if value not in COMMENTS:
                raise ValueError(f'Untranslated comment: {value}')
            value=COMMENTS[value]
        elif token.type==tokenize.NAME and value=='display':
            value='display_english'
        elif token.type==tokenize.NAME and value=='print':
            value='print_english'
        result.append(token._replace(string=value))
    return tokenize.untokenize(result)

def presentation_helpers(labels):
    return """
# Presentation-only translation; calculation objects and export schemas stay unchanged.
_ENGLISH_LABELS = """ + pprint.pformat(labels, width=92, sort_dicts=False) + """

def english_output(value):
    if isinstance(value, pd.DataFrame):
        return value.rename(index=_ENGLISH_LABELS, columns=_ENGLISH_LABELS)
    if isinstance(value, pd.Series):
        shown = value.rename(index=_ENGLISH_LABELS)
        shown.name = _ENGLISH_LABELS.get(value.name, value.name)
        return shown
    if isinstance(value, dict):
        return {_ENGLISH_LABELS.get(k, k): english_output(v) for k, v in value.items()}
    if isinstance(value, list):
        return [english_output(v) for v in value]
    if isinstance(value, tuple):
        return tuple(english_output(v) for v in value)
    if isinstance(value, str):
        return _ENGLISH_LABELS.get(value, value)
    return value

def display_english(*objects):
    with pd.option_context('display.max_colwidth', None, 'display.max_columns', None):
        display(*(english_output(obj) for obj in objects))

def print_english(*objects, **kwargs):
    print(*(english_output(obj) for obj in objects), **kwargs)
"""

def main():
    report=[]
    for original in sorted((ROOT/'notebooks').glob('*.ipynb')):
        n=int(original.name[:2])
        nb=nbformat.read(original,as_version=4)
        code_source='\\n'.join(c.source for c in nb.cells if c.cell_type=='code')
        # Include only labels that this notebook actually uses.
        labels={k:v for k,v in LABELS.items() if k in code_source}
        for i,cell in enumerate(nb.cells):
            if cell.cell_type=='markdown':
                cell.source=opening(n) if i==0 else MD[n][i]
            elif cell.cell_type=='code':
                cell.source=translate_code(cell.source)
                if i==2:
                    at=cell.source.rfind('print_english(')
                    assert at>=0
                    cell.source=cell.source[:at]+presentation_helpers(labels)+'\n'+cell.source[at:]
                if n==2 and i==8:
                    cell.source=cell.source.replace('color=NAVY,fontsize=15', "color=('white' if cm[i,j]>cm.max()/2 else NAVY),fontsize=15")
                if n==3 and i==6:
                    old="json.dumps({k:v for k,v in bilan.items() if k!='tests_deference'},ensure_ascii=False,indent=2)"
                    new="json.dumps(english_output({k:v for k,v in bilan.items() if k!='tests_deference'}),ensure_ascii=False,indent=2)"
                    assert old in cell.source
                    cell.source=cell.source.replace(old,new)
                cell.outputs=[]
                cell.execution_count=None
                compile(cell.source,f'{original.name}:cell-{i}','exec')
        nb.metadata.course.update({
          'title':'IoT and Mobile Applications for Smart Healthcare',
          'language':'en',
          'programme':'Master Management de l’intelligence artificielle en santé (MIAS) — Centrale Lille',
          'programme_url':'https://centralelille.fr/formation/masters/master-mias/',
          'instructor_url':'https://sites.google.com/view/kim-phuc-tran',
          'affiliation':'ENSAIT – Université de Lille · GEMTEX',
          'source_language':'fr',
          'source_notebook':'../'+original.name,
          'translation_scope':'English teaching text and display labels; unchanged calculations, values and schemas',
        })
        nb.metadata.colab.name=original.name
        nbformat.validate(nb)
        dest=OUT/original.name
        nbformat.write(nb,dest)
        report.append({'notebook':str(dest.relative_to(ROOT)),'cells':len(nb.cells),
                       'code_cells':sum(c.cell_type=='code' for c in nb.cells)})
    (ROOT/'.validation').mkdir(exist_ok=True)
    (ROOT/'.validation/english_notebook_translation.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))



if __name__ == "__main__":
    main()

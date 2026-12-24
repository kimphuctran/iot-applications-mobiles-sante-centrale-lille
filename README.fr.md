# IoT et applications mobiles pour la santé intelligente

[English](README.md) · **Français** · [Nederlands](README.nl.md) · [Tiếng Việt](README.vi.md)

## Laboratoire pédagogique · Master MIAS · Centrale Lille

**[Master Management de l’intelligence artificielle en santé (MIAS) — Centrale Lille](https://centralelille.fr/formation/masters/master-mias/)**

Cours conçu et enseigné par **[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran)** — **ENSAIT – Université de Lille · GEMTEX**. Le laboratoire relie ses recherches en IA industrielle, apprentissage centré sur l’humain, explicabilité, apprentissage fédéré et aide à la décision aux questions de projet rencontrées en santé.

Cinq ateliers interactifs relient le signal, le modèle, la décision et le projet.
Chaque atelier propose des paramètres modifiables, des résultats calculés, un
ou plusieurs graphiques SVG, une méthode expliquée, une question à discuter,
une réinitialisation et des exports CSV/JSON.

**Toutes les données sont synthétiques ou hypothétiques.** Elles permettent
d’explorer les méthodes, de comparer des scénarios et d’expliciter les hypothèses.

[Ouvrir le laboratoire](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=fr) · [Programme officiel MIAS](https://centralelille.fr/formation/masters/master-mias/)

## Choisir la langue

Le laboratoire s’ouvre en anglais par défaut. Le sélecteur propose l’anglais,
le français, le néerlandais et le vietnamien. Il conserve les
paramètres des cinq cas, la réponse saisie, le cas actif et les rubriques d’aide
ouvertes. Les libellés, graphiques, méthodes, descriptions d’accessibilité
et textes des exports suivent la langue choisie. Les catalogues et notebooks
sont disponibles en français et en anglais. Les calculs restent
communs. Les titres originaux des livres et les liens sources sont conservés.

[English](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=en) · [Français](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=fr) · [Nederlands](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=nl) · [Tiếng Việt](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=vi)

Pour partager un cas en anglais, utilisez `?lang=en#case-N`. La langue figure
dans l’URL. Les paramètres et réponses restent uniquement dans la mémoire de
l’onglet. Les cinq notebooks anglais autonomes sont dans `notebooks/en/`.

## Les cinq cas

| Cas | Atelier interactif | Parcours essentiel | Notebook autonome |
|---|---|---|---|
| 1 | [Du capteur à une mesure exploitable](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=fr#case-1) | 20 min | [Ouvrir](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/01_acquisition_iomt.ipynb) · [Fichier](notebooks/01_acquisition_iomt.ipynb) |
| 2 | [Une performance dépend de sa population](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=fr#case-2) | 25 min | [Ouvrir](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/02_validation_ia.ipynb) · [Fichier](notebooks/02_validation_ia.ipynb) |
| 3 | [HCLM : une action doit rester admissible](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=fr#case-3) | 20 min | [Ouvrir](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/03_hclm_decision.ipynb) · [Fichier](notebooks/03_hclm_decision.ipynb) |
| 4 | [Partager un modèle, préserver le sens des données](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=fr#case-4) | 25 min | [Ouvrir](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/04_federation_fhir.ipynb) · [Fichier](notebooks/04_federation_fhir.ipynb) |
| 5 | [Un pilote exige des ressources et des preuves](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=fr#case-5) | 20 min | [Ouvrir](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/05_economie_evaluation.ipynb) · [Fichier](notebooks/05_economie_evaluation.ipynb) |

Les notebooks contiennent des questions, un corrigé concis repliable et un
prolongement facultatif. Leur code n'importe aucun fichier du dépôt : ils
fonctionnent indépendamment les uns des autres.

## Pour les étudiants

1. Ouvrir un atelier et examiner son résultat initial.
2. Modifier une hypothèse, lire la méthode et expliquer ce qui change.
3. Ouvrir le notebook dans Colab, choisir **Exécution → Tout exécuter**, puis
   modifier la cellule de paramètres et réexécuter la suite.

L'interface ne demande ni compte ni clé API. Colab peut demander un compte
Google pour exécuter un notebook ; le même fichier fonctionne dans Jupyter.
Les bibliothèques nécessaires sont NumPy, pandas, matplotlib et scikit-learn.

Le deuxième notebook entraîne réellement une petite forêt aléatoire sur un
jeu de personnes fictives. Il compare deux protocoles de partage et calcule
la confusion et la calibration sur les personnes du jeu synthétique réservées
pour le test.

Chaque notebook crée un dossier `sorties_cas_N` avec ses résultats et données
synthétiques. Dans Colab, le panneau **Fichiers** permet de les télécharger.
Les sorties présentes dans les notebooks ont été obtenues en exécutant leurs
cellules Python dans l'ordre.

## Repères numériques du scénario initial

| Cas | Résultat et interprétation |
|---|---|
| 1 | 30 min à 500 Hz et 16 bits : 900 000 valeurs, 1,8 Mo bruts ; les métadonnées et le protocole radio complet sont exclus. |
| 2 | Sensibilité 90 %, spécificité 95 %, prévalence 1 % : VPP ≈ 15,38 %. Si aucun positif n'est attendu, la VPP reste non définie. |
| 3 | 200 demandes/j ; deux personnes × 4 h/j ; 3 min/revue : capacité 160/j, charge 1,25. La limite pédagogique 0,9 ferme la déférence. |
| 4 | Poids 100/300/600 et mises à jour +0,02/+0,04/−0,01 : agrégat 0,008 ; sans C, 0,035 ; sans population participante, aucune moyenne. |
| 5 | Travail requis 10 h/j contre 8 h/j disponibles ; déficit annuel 500 h ; ressources de première année 161 500 €. À trois événements/personne/j : 217 750 € et 1 750 h de déficit. |

Le contrôle FHIR porte sur quatre conditions du contrat local : 5 000 valeurs,
2 ms, mV et absence de contradiction `value[x]` / `dataAbsentReason`. La validation
complète FHIR R4, les profils, les terminologies et la résolution des références
Patient/Device sont des vérifications complémentaires. L'export peut contenir les
incohérences choisies pour l'exercice et les conserve pour l'analyse.

Les limites HCLM de qualité, fraîcheur, charge et audit sont des hypothèses
déclarées pour l’exercice. Les bornes d’erreur et de délai sont fournies au modèle ;
leur estimation relève d’un protocole d’audit distinct. L’autorité d’un professionnel
est une condition explicite du scénario. Les conditions sont conjointes ; un score
élevé ne compense pas une preuve périmée ou une alternative inexécutable.

## Exécuter le site localement

Le site est statique, sans compilation ni service applicatif. Depuis la racine :

```bash
python -m http.server 8000
```

Ouvrir `http://localhost:8000/?lang=fr`. Un serveur HTTP permet le chargement des JSON ;
ouvrir directement `index.html` avec `file://` peut les bloquer.

Le site utilise seulement HTML, CSS et JavaScript natif. Aucun CDN, traceur,
police distante ou appel à un service d'IA n'est nécessaire. Les seuls
chargements automatiques sont les fichiers du même site. Les liens Colab,
GitHub et sources externes s'ouvrent à la demande.

## Structure et maintenance

- `data/module_index.json` : métadonnées communes, ancres, chemins de notebooks,
  dépôt et branche **master**. L'interface et le générateur de notebooks lisent ce fichier.
- `assets/models.js` : calculs purs, indépendants du navigateur.
- `assets/content.js` : contenu pédagogique français.
- `assets/i18n.js` : traductions des ateliers et textes de la page en quatre langues.
- `assets/lab.js` et `assets/lab.css` : contrôles, graphiques, choix de langue et interface accessible.
- `notebooks/` et `notebooks/en/` : notebooks français et anglais autonomes, avec sorties exécutées.
- `data/books_catalogue.json` : notices publiques d'ouvrages, statuts distincts et liens.
- `law/legal.json` : repères juridiques datés et sources publiques ; à réexaminer avant déploiement.
- `tools/build_notebooks.py` : régénération des notebooks à partir des textes et code sources.
- `tools/execute_notebooks.py` : exécution Python locale des cellules ordinaires,
  avec capture des textes, tableaux et figures, sans ouvrir de noyau réseau.
- `tests/models.test.js` : tests des unités et cas limites numériques.
- `tests/i18n.test.js` : couverture des traductions, métadonnées et conservation de l’état lors du changement de langue.
- `tools/translate_notebooks_en.py` et `tools/execute_notebooks_en.py` : construction et exécution des cinq versions anglaises.

Les pages de catalogue sont repliables et ne distribuent aucun manuscrit.
Les statuts « publié », « sous presse » ou « en préparation » restent visibles.
Les contenus de tiers conservent leurs licences propres.

## Vérification

```bash
npm test
python -m pip install -r requirements.txt
python tools/execute_notebooks.py
python tools/execute_notebooks_en.py
```

Les tests ciblent les risques numériques utiles : capacité nulle, aucun
participant fédéré, VPP sans dénominateur, pertes totales, saturation radio,
renormalisation, incohérence d'observation et cohérence de coût.
Le rapport local d'exécution est placé dans `.validation/` (non publié).

Pour reconstruire les notebooks après une modification de leur source :

```bash
python tools/build_notebooks.py
python tools/execute_notebooks.py
python tools/execute_notebooks_en.py
```

Les paramètres peuvent être modifiés sans importer GitHub. Les assertions
de référence restent indépendantes des scénarios étudiants, ou vérifient
uniquement une propriété structurelle du calcul.

## Données, accès et accessibilité

Les simulations ne transmettent pas les paramètres ou notes. L'état reste
uniquement en mémoire dans l'onglet et n'utilise pas de stockage persistant.
Le rapport JSON inclut la réponse libre uniquement si l'étudiant choisit
l'export. Le CSV contient les résultats calculés à partir des données synthétiques
du scénario.

La navigation des cas prend en charge les flèches du clavier, Début et Fin.
Les champs possèdent des labels ; les graphiques SVG ont titres et descriptions,
et les résultats essentiels restent disponibles sous forme de texte ou tableau.
Les états utilisent des mots en plus de la couleur. La mise en page s'adapte
aux petits écrans et respecte la préférence de réduction des animations.

## Sources et citation

Les sources primaires sont liées dans chaque notebook et dans l'interface :
HL7 FHIR R4, McMahan et al. (2017), scikit-learn, Guo et al. (2017), IMDRF,
DECIDE-AI et les travaux de l'enseignant. Le cadre HCLM structure l'admissibilité,
la capacité et la gouvernance dans les scénarios étudiés.

Utiliser `CITATION.cff` pour citer le laboratoire. Citer aussi les publications
originales lorsque leurs méthodes sont employées.

## Licences

- Code Python/JavaScript : **MIT** — voir `LICENSE`.
- Textes et figures pédagogiques originaux : **CC BY 4.0** — voir `LICENSE-CONTENT.md`.
- Sources tierces citées : droits et licences des auteurs et éditeurs concernés.

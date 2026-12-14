# CVision AI

**Analyse de CV et accompagnement à la recherche d’emploi**

CVision aide les candidats à comprendre comment leur CV est lu, à repérer les compétences mises en avant et à adapter leur candidature à un poste. Cinq coachs virtuels proposent des styles de conseil différents.

![Accueil de CVision avec Nova, l’un des cinq coachs](docs/screenshots/01-accueil.png)

## Du CV à la candidature

1. **Choisir un coach.** Scouty, Nova, Blaze, Sage et Echo accompagnent la lecture du CV.
2. **Déposer son CV.** Le moteur extrait le texte, identifie les rubriques et repère les compétences.
3. **Examiner les résultats.** Le score ATS estime la lisibilité du document pour les logiciels de recrutement. La comparaison sémantique aide à repérer les offres pertinentes.
4. **Adapter sa candidature.** Le modèle de langage propose des améliorations, une reformulation du CV ou une lettre de motivation ciblée.

![Les cinq coachs et leurs spécialités](docs/screenshots/03-mascottes.png)

### Analyse avec Scouty

![Zone de dépôt du CV et présentation de Scouty](docs/screenshots/05-analyse.png)

<details>
<summary>Voir les fonctionnalités, les formules et la version mobile</summary>

### Fonctionnalités

![Parcours de candidature en quatre étapes](docs/screenshots/02-fonctions.png)

### Formules présentées sur le site

![Comparaison des formules Free, Pro et Max](docs/screenshots/04-tarifs.png)

### Accueil mobile

<img src="docs/screenshots/06-mobile.png" width="320" alt="Accueil mobile avec Nova">

</details>

## Architecture

| Composant | Technologies | Emplacement |
| --- | --- | --- |
| Interface | Next.js 16, React 19, TypeScript, Tailwind CSS, Framer Motion | [frontend](backend/frontend) |
| API HTTP | Python, FastAPI, Uvicorn | [routes](backend/app/api/routes.py) |
| Lecture et analyse | pdfplumber, python-docx, spaCy, Sentence Transformers | [NLP](backend/app/nlp) |
| Score et rapprochement avec les offres | scikit-learn, NumPy | [ML](backend/app/ml) |
| Génération de texte | Kimi K3.1 Pro via NVIDIA, flux SSE | [client LLM](backend/app/llm/client.py) |

## Démarrage local

Prévoir Python 3.11, Node.js 22 et npm. Les commandes ci-dessous utilisent PowerShell depuis la racine du dépôt.

### 1. Installer le serveur

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m spacy download fr_core_news_md
Copy-Item .env.example .env
```

Pour activer la génération de texte, renseigner `NVIDIA_API_KEY` dans `backend/.env`. Le modèle configuré est `moonshotai/kimi-k3.1-pro`. Garder la clé côté serveur et ne jamais publier le fichier `.env`. Le premier calcul de similarité peut nécessiter le téléchargement du modèle multilingue MiniLM.

### 2. Lancer l’API

Dans le même terminal, depuis `backend` :

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Vérifier [la disponibilité du serveur](http://127.0.0.1:8000/health) ou explorer [la documentation interactive](http://127.0.0.1:8000/docs).

### 3. Lancer l’interface

Dans un second terminal, depuis la racine du dépôt :

```powershell
cd backend/frontend
npm ci
npm run dev
```

Ouvrir [CVision](http://localhost:3000) et sélectionner un coach pour accéder à l’espace d’analyse.

## Données de démonstration

Utiliser un CV fictif pour les essais. Le serveur enregistre les documents dans `backend/uploads` et les rend accessibles via `/uploads`. Les fonctions génératives peuvent transmettre des extraits du CV à NVIDIA. Réserver cette configuration au développement local.

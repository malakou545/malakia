# Système de Diagnostic Médical Multi-Agents

Projet académique de système multi-agents médical utilisant LangGraph pour simuler un workflow d'orientation clinique.

**Professeur:** Pr. Mohamed YOUSSFI

## 📋 Table des matières

- [Contexte](#contexte)
- [Architecture](#architecture)
- [Technologies](#technologies)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [API Endpoints](#api-endpoints)
- [LangGraph Studio](#langgraph-studio)
- [Tests](#tests)
- [Structure du projet](#structure-du-projet)

## 🎯 Contexte

Ce projet est un exercice académique visant à concevoir une application multi-agents basée sur LangGraph pour simuler un workflow d'orientation clinique. Le système permet de:

- Recueillir des informations patient
- Produire une synthèse clinique préliminaire
- Intégrer une validation humaine par un médecin traitant
- Générer un rapport final structuré

### ⚠️ Avertissement Important

**Ce système est un exercice académique et ne constitue pas un dispositif médical.**
- Le système ne fournit pas de diagnostic définitif
- Le système ne remplace pas une consultation médicale
- Toute décision médicale doit être prise par un professionnel de santé qualifié

## 🏗️ Architecture

```
project/
├── backend/
│   ├── app/
│   │   ├── graph.py              # Configuration LangGraph
│   │   ├── state.py              # État partagé du graphe
│   │   ├── api.py                # Endpoints FastAPI
│   │   ├── nodes/                # Agents du système
│   │   │   ├── supervisor.py
│   │   │   ├── diagnostic_agent.py
│   │   │   ├── physician_review.py
│   │   │   └── report_agent.py
│   │   └── tools/                # Outils des agents
│   │       ├── patient_tools.py
│   │       ├── care_tools.py
│   │       └── mcp_client.py
│   ├── langgraph.json            # Configuration LangGraph Studio
│   └── requirements.txt          # Dépendances Python
├── mcp_server/
│   ├── server.py                 # Serveur MCP
│   └── data/                     # Données MCP
├── frontend/
│   └── app.py                    # Interface Streamlit
└── README.md
```

## 🛠️ Technologies

- **Backend:** Python, LangGraph, LangChain
- **API:** FastAPI
- **MCP:** Model Context Protocol
- **Frontend:** Streamlit
- **LLM:** Compatible avec OpenAI, Anthropic, etc.

## 📦 Installation

### Prérequis

- Python 3.10 ou supérieur
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Cloner le projet**

```bash
cd C:\Users\malak\CascadeProjects\medical-diagnostic-system
```

2. **Installer les dépendances backend**

```bash
cd backend
pip install -r requirements.txt
```

3. **Installer les dépendances frontend**

```bash
cd ../frontend
pip install -r requirements.txt
```

## 🚀 Utilisation

### 1. Démarrer le serveur MCP (optionnel)

```bash
cd mcp_server
python server.py
```

### 2. Démarrer l'API FastAPI

```bash
cd backend
python -m app.api
```

Ou avec uvicorn:

```bash
uvicorn app.api:app --reload --host 0.0.0.0 --port 8000
```

L'API sera accessible sur `http://localhost:8000`

### 3. Démarrer le frontend Streamlit

```bash
cd frontend
streamlit run app.py
```

L'interface sera accessible sur `http://localhost:8501`

### 4. Accéder à la documentation API

Ouvrez votre navigateur sur `http://localhost:8000/docs` pour voir la documentation interactive Swagger UI.

## 🔌 API Endpoints

### Sessions

- `POST /sessions/start` - Démarrer une nouvelle session
  ```json
  {
    "patient_case": "Description du cas patient"
  }
  ```

### Consultations

- `POST /consultation/start` - Démarrer une consultation
  ```json
  {
    "thread_id": "uuid",
    "patient_case": "Description du cas patient"
  }
  ```

- `POST /consultation/resume` - Reprendre une consultation
  ```json
  {
    "thread_id": "uuid",
    "action": "answer_patient",
    "data": {
      "answer": "Réponse du patient"
    }
  }
  ```

- `GET /consultation/{thread_id}` - Obtenir l'état d'une consultation

- `GET /consultation/{thread_id}/report` - Obtenir le rapport final

- `DELETE /consultation/{thread_id}` - Supprimer une consultation

## 🎨 LangGraph Studio

### Visualiser le graphe

1. Assurez-vous d'avoir LangGraph Studio installé
2. Naviguez vers le dossier backend
3. Ouvrez LangGraph Studio
4. Le graphe `medical_graph` sera automatiquement chargé depuis `langgraph.json`

### Tester dans LangGraph Studio

1. **Démarrer une session**
   - Cliquez sur "New Thread"
   - Entrez un cas patient initial

2. **Suivre le workflow**
   - Observez les transitions entre les nœuds
   - Vérifiez les états intermédiaires
   - Testez les interruptions patient et médecin

3. **Vérifier les outputs**
   - Questions posées au patient (5 questions)
   - Synthèse clinique préliminaire
   - Recommandation intermédiaire
   - Revue médecin
   - Rapport final

## 🧪 Tests

### Cas de test recommandés

#### Cas 1: Syndrome respiratoire simple
```
Cas: Patient de 35 ans avec toux et fièvre légère depuis 2 jours
```

#### Cas 2: Cas avec red flags
```
Cas: Patient de 50 ans avec douleur thoracique et difficulté respiratoire
```

#### Cas 3: Cas bénin
```
Cas: Patient de 25 ans avec malaise général léger
```

### Vérifications pour chaque scénario

- ✅ 5 questions posées au patient
- ✅ Synthèse clinique préliminaire générée
- ✅ Recommandation intermédiaire fournie
- ✅ Revue médecin effectuée
- ✅ Rapport final généré avec avertissement

## 📊 Workflow du système

```
START
|
v
Supervisor
|
v
DiagnosticAgent
|
+--> Tool: ask_patient (boucle jusqu'à 5 questions)
|
+--> Tool: recommend_interim_care
|
v
Supervisor
|
v
PhysicianReview (Human-in-the-Loop)
|
v
Supervisor
|
v
ReportAgent
|
v
Supervisor
|
v
END
```

## 🔧 Agents du système

### 1. Supervisor
Orchestre le workflow et décide de l'étape suivante.

### 2. Diagnostic Agent
- Pose 5 questions successives au patient
- Réalise une pré-analyse
- Produit une synthèse clinique préliminaire
- Génère une recommandation intermédiaire

### 3. Physician Review
- Étape Human-in-the-Loop
- Reçoit la synthèse clinique et la recommandation intermédiaire
- Propose un traitement ou une conduite à tenir

### 4. Report Agent
- Génère le rapport final structuré
- Inclut toutes les informations collectées
- Ajoute l'avertissement obligatoire

## 🛡️ Sécurité et Éthique

- Le système est explicitement présenté comme un exercice académique
- Le terme "diagnostic" est remplacé par "orientation clinique préliminaire"
- Le rapport final mentionne obligatoirement: "Ce système ne remplace pas une consultation médicale."
- Les recommandations sont prudentes et générales

## 📝 Livrables

- ✅ Code source complet (backend, API, MCP, frontend)
- ✅ README.md avec instructions d'installation et d'exécution
- ✅ Configuration LangGraph Studio
- ✅ Tests dans LangGraph Studio

## 🎓 Bonus possibles

Pour aller plus loin:

- [ ] Sortie JSON structurée avec Pydantic
- [ ] Gestion avancée des erreurs
- [ ] Persistance en base de données
- [ ] Export PDF du rapport
- [ ] Historique des consultations
- [ ] Docker / docker-compose
- [ ] Tests unitaires et tests d'intégration

## 📞 Support

Pour toute question concernant ce projet académique, veuillez contacter:
- **Professeur:** Pr. Mohamed YOUSSFI

## 📄 Licence

Ce projet est un exercice académique à des fins éducatives uniquement.

---

**Note:** Ce système ne doit pas être utilisé dans un contexte médical réel. Il s'agit d'une démonstration technique des capacités de LangGraph pour les systèmes multi-agents.

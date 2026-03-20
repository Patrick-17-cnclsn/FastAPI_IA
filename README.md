# 🤖 Assistant IA (FastAPI + Streamlit)

Un assistant conversationnel complet utilisant l'intelligence artificielle, capable de fonctionner en local avec **Ollama** ou dans le cloud avec **Groq API**.

## ✨ Fonctionnalités
- 💬 **Chat en temps réel** : Interface fluide développée avec Streamlit.
- 🧠 **Multi-moteurs IA** : Compatible avec Ollama (Llama 3, Mistral, etc.) et Groq (Llama 3 70B).
- 📂 **Persistance** : Historique des conversations sauvegardé dans une base de données SQLite.
- ⚡ **API Moderne** : Backend asynchrone ultra-rapide avec FastAPI.

## 🛠️ Technologies
- **Langage** : Python 3.10+
- **Backend** : FastAPI, SQLAlchemy, Pydantic
- **Frontend** : Streamlit
- **IA** : Ollama (Local), Groq (Cloud)
- **Base de données** : SQLite

## 🚀 Installation & Utilisation

### 1. Cloner le projet
```bash
git clone https://github.com/votre-username/votre-projet.git
cd votre-projet
```

### 2. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 3. Configurer l'environnement
Créez un fichier `.env` à la racine (voir `.env.example`) :
```env
USE_GROQ=false  # Mettre à true pour utiliser Groq
GROQ_API_KEY=votre_cle_api_ici
```

### 4. Lancer l'application
- **Démarrer le Backend (API) :**
  ```bash
  uvicorn main:app --reload
  ```
- **Démarrer le Frontend (UI) :**
  ```bash
  streamlit run app/streamlit_app.py
  ```

---
*Projet développé dans le cadre d'un portfolio technique.*

# 🚀 Guide de Déploiement

Votre projet est maintenant configuré pour fonctionner **en local avec Ollama** ET **en cloud avec Groq API** !

---

## 📍 Mode LOCAL (Développement)

**Par défaut**, votre projet utilise Ollama en local. Aucune configuration nécessaire !

```bash
# Démarrer l'API
uvicorn main:app --reload

# Démarrer Streamlit (dans un autre terminal)
streamlit run streamlit_app.py
```

✅ Utilise Ollama (gratuit, local)

---

## ☁️ Mode CLOUD (Production)

### 1️⃣ Obtenir une clé API Groq (GRATUIT)

1. Allez sur https://console.groq.com
2. Créez un compte gratuit
3. Allez dans "API Keys"
4. Créez une nouvelle clé et copiez-la

### 2️⃣ Configurer les variables d'environnement

Créez un fichier `.env` à la racine du projet :

```bash
USE_GROQ=true
GROQ_API_KEY=votre_clé_api_ici
```

### 3️⃣ Déployer sur Render (GRATUIT)

**Pour l'API FastAPI :**

1. Créez un compte sur https://render.com
2. Créez un nouveau "Web Service"
3. Connectez votre repo GitHub/GitLab
4. Configuration :
   - **Build Command** : `pip install -r requirements.txt`
   - **Start Command** : `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Variables d'environnement** :
     - `USE_GROQ=true`
     - `GROQ_API_KEY=votre_clé`

**Pour Streamlit :**

1. Sur Render, créez un autre "Web Service"
2. Configuration :
   - **Build Command** : `pip install -r requirements.txt`
   - **Start Command** : `streamlit run streamlit_app.py --server.port $PORT --server.address 0.0.0.0`
3. Modifiez `API_URL` dans `streamlit_app.py` avec l'URL de votre API Render

### 4️⃣ Alternative : Railway (GRATUIT pour débuter)

1. Créez un compte sur https://railway.app
2. Cliquez "New Project" → "Deploy from GitHub repo"
3. Ajoutez les variables d'environnement dans les settings

---

## 🔄 Basculer entre les modes

**Local (Ollama)** :
```bash
# Ne pas définir USE_GROQ ou mettre false
USE_GROQ=false
```

**Cloud (Groq)** :
```bash
USE_GROQ=true
GROQ_API_KEY=votre_clé
```

---

## 📊 Vérification

Au démarrage, vous verrez un message :
- `💻 Mode LOCAL : Utilisation d'Ollama` → Mode développement
- `🌐 Mode CLOUD : Utilisation de Groq API` → Mode production

---

## 💡 Avantages de cette configuration

✅ **Gratuit** : Ollama local + Groq API gratuite
✅ **Flexible** : Switch facile entre local et cloud
✅ **Complet** : Architecture professionnelle pour votre BTS
✅ **Performant** : Groq est ultra-rapide en production

---

## 🆘 Besoin d'aide ?

- **Groq API** : https://console.groq.com/docs
- **Render** : https://render.com/docs
- **Railway** : https://docs.railway.app

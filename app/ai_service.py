import os
from langchain_ollama import OllamaLLM
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# Configuration : utilise Groq en production, Ollama en local
USE_GROQ = os.getenv("USE_GROQ", "false").lower() == "true"
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

#Modèle utilisé
MODEL_NAME = "llama3.2"
GROQ_MODEL = "llama-3.1-70b-versatile"  # Modèle Groq similaire

# Personnalité de l'assistant
SYSTEM_PROMPT = """Tu es un assistant IA intelligent et bienveillant.
Tu réponds toujours en français, de manière claire et concise.
Si tu ne sais pas quelque chose, dis-le honnêtement."""

prompt_template = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human", "{question}"),
])

# Choix du modèle selon l'environnement
if USE_GROQ and GROQ_API_KEY:
    print(" CLOUD : Utilisation de Groq API")
    llm = ChatGroq(model=GROQ_MODEL, api_key=GROQ_API_KEY, temperature=0.7)
else:
    print(" Mode LOCAL : Utilisation d'Ollama")
    llm = OllamaLLM(model=MODEL_NAME)

chain = prompt_template | llm


def ask_ai(question: str) -> str:
    """Envoie une question à l'IA et retourne la réponse."""
    try:
        response = chain.invoke({"question": question})
        return response
    except Exception as e:
        return f"Erreur IA : {str(e)}"


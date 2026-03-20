from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import engine, get_db
from app.models import Base, Conversation
from app.schemas import MessageRequest, MessageResponse
from app.ai_service import ask_ai

# Crée les tables dans la base de données au démarrage
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Assistant IA", description="Un assistant IA simple avec FastAPI + Ollama")


@app.get("/")
def root():
    return {"message": "Bienvenue sur l'Assistant IA 🤖"}


@app.post("/chat", response_model=MessageResponse)
def chat(request: MessageRequest, db: Session = Depends(get_db)):
    """Envoie un message à l'IA et sauvegarde l'échange."""
    reply = ask_ai(request.message)

    # Sauvegarde dans la base de données
    conversation = Conversation(user_msg=request.message, bot_reply=reply)
    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return conversation


@app.get("/history", response_model=list[MessageResponse])
def get_history(db: Session = Depends(get_db)):
    """Retourne tout l'historique des conversations."""
    return db.query(Conversation).order_by(Conversation.created_at.desc()).all()


@app.delete("/history")
def clear_history(db: Session = Depends(get_db)):
    """Supprime tout l'historique."""
    db.query(Conversation).delete()
    db.commit()
    return {"message": "Historique supprimé"}


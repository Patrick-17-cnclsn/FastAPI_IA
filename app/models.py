from sqlalchemy import Column, Integer, Text, DateTime
from datetime import datetime
from app.database import Base


class Conversation(Base):
    """Table qui stocke chaque échange avec l'assistant."""
    __tablename__ = "conversations"

    id         = Column(Integer, primary_key=True, index=True)
    user_msg   = Column(Text, nullable=False)       # message de l'utilisateur
    bot_reply  = Column(Text, nullable=False)        # réponse de l'IA
    created_at = Column(DateTime, default=datetime.utcnow)  # horodatage


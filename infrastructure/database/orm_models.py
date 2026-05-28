# Arquivo responsável pelo mapeamento objeto-relacional (ORM) usando SQLAlchemy.

from sqlalchemy import Column, Integer, String, Float
from infrastructure.database.connection import Base

class ClientModel(Base):
    __tablename__ = "clients"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    tipo_solicitacao = Column(String)
    valor_patrimonio = Column(Float)
    status = Column(String)
    prioridade = Column(String, nullable=True)

class WebhookEventModel(Base):
    __tablename__ = "webhook_events"
    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(String, unique=True, index=True)
    card_id = Column(String)
    cliente_email = Column(String)
    timestamp = Column(String)
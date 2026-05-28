# Arquivo responsável pela implementacao dos repositorios que interagem com o banco de dados.

from sqlalchemy.orm import Session
from domain.interfaces import ClientRepositoryInterface, WebhookEventRepositoryInterface
from domain.entities import Client, WebhookEvent
from infrastructure.database.orm_models import ClientModel, WebhookEventModel

class SQLAlchemyClientRepository(ClientRepositoryInterface):
    def __init__(self, db: Session):
        self.db = db

    def save(self, client: Client) -> Client:
        db_client = ClientModel(
            nome=client.nome,
            email=client.email,
            tipo_solicitacao=client.tipo_solicitacao,
            valor_patrimonio=client.valor_patrimonio,
            status=client.status,
            prioridade=client.prioridade
        )
        self.db.add(db_client)
        self.db.commit()
        self.db.refresh(db_client)
        client.id = db_client.id
        return client

    def get_by_email(self, email: str) -> Client | None:
        db_client = self.db.query(ClientModel).filter(ClientModel.email == email).first()
        if not db_client:
            return None
        return Client(
            id=db_client.id,
            nome=db_client.nome,
            email=db_client.email,
            tipo_solicitacao=db_client.tipo_solicitacao,
            valor_patrimonio=db_client.valor_patrimonio,
            status=db_client.status,
            prioridade=db_client.prioridade
        )

    def update(self, client: Client) -> Client:
        db_client = self.db.query(ClientModel).filter(ClientModel.id == client.id).first()
        if db_client:
            db_client.status = client.status
            db_client.prioridade = client.prioridade
            self.db.commit()
        return client

class SQLAlchemyWebhookEventRepository(WebhookEventRepositoryInterface):
    def __init__(self, db: Session):
        self.db = db

    def exists(self, event_id: str) -> bool:
        return self.db.query(WebhookEventModel).filter(WebhookEventModel.event_id == event_id).first() is not None

    def save(self, event: WebhookEvent) -> WebhookEvent:
        db_event = WebhookEventModel(
            event_id=event.event_id,
            card_id=event.card_id,
            cliente_email=event.cliente_email,
            timestamp=event.timestamp
        )
        self.db.add(db_event)
        self.db.commit()
        self.db.refresh(db_event)
        event.id = db_event.id
        return event
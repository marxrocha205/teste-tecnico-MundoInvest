# Arquivo responsável por processar o webhook do Pipefy.
# Garante a idempotência, aplica regras de prioridade baseadas no patrimônio e atualiza o banco.

from domain.entities import WebhookEvent
from domain.interfaces import ClientRepositoryInterface, WebhookEventRepositoryInterface, PipefyServiceInterface

class ProcessWebhookUseCase:
    def __init__(
        self, 
        client_repo: ClientRepositoryInterface, 
        webhook_repo: WebhookEventRepositoryInterface,
        pipefy_service: PipefyServiceInterface
    ):
        self.client_repo = client_repo
        self.webhook_repo = webhook_repo
        self.pipefy_service = pipefy_service

    def execute(self, event_id: str, card_id: str, cliente_email: str, timestamp: str) -> bool:
        # Verificacao de idempotencia para evitar duplicidade
        if self.webhook_repo.exists(event_id):
            return False
            
        event = WebhookEvent(event_id=event_id, card_id=card_id, cliente_email=cliente_email, timestamp=timestamp)
        self.webhook_repo.save(event)

        client = self.client_repo.get_by_email(cliente_email)
        if not client:
            raise ValueError("Cliente não encontrado.")

        # Regra de negocio: definicao de prioridade com base no patrimonio
        if client.valor_patrimonio >= 200000:
            client.prioridade = "prioridade_alta"
        else:
            client.prioridade = "prioridade_normal"

        client.status = "Processado"
        self.client_repo.update(client)

        # Simula atualizacao no Pipefy
        self.pipefy_service.simulate_update_card_field(client)
        
        return True
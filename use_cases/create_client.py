# Arquivo responsável pelo caso de uso de criação de cliente.
# Valida e persiste o cliente com status inicial e aciona a simulação do Pipefy.

from domain.entities import Client
from domain.interfaces import ClientRepositoryInterface, PipefyServiceInterface

class CreateClientUseCase:
    def __init__(self, client_repo: ClientRepositoryInterface, pipefy_service: PipefyServiceInterface):
        self.client_repo = client_repo
        self.pipefy_service = pipefy_service

    def execute(self, nome: str, email: str, tipo_solicitacao: str, valor_patrimonio: float) -> Client:
        client = Client(
            nome=nome,
            email=email,
            tipo_solicitacao=tipo_solicitacao,
            valor_patrimonio=valor_patrimonio,
            status="Aguardando Análise" # Status inicial conforme regra de negocio
        )
        saved_client = self.client_repo.save(client)
        
        # Simula o envio do GraphQL estruturado para o Pipefy
        self.pipefy_service.simulate_create_card(saved_client)
        
        return saved_client
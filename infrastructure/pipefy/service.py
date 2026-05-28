# Arquivo responsável por implementar a interface do servico do Pipefy, 
# simulando a integracao.

import json
from domain.interfaces import PipefyServiceInterface
from domain.entities import Client
from infrastructure.pipefy.graphql_mutations import CREATE_CARD_MUTATION, UPDATE_CARD_FIELD_MUTATION

class MockPipefyService(PipefyServiceInterface):
    def simulate_create_card(self, client: Client) -> str:
        # Estrutura exata do payload GraphQL simulando o envio ao Pipefy
        payload = {
            "query": CREATE_CARD_MUTATION,
            "variables": {
                "pipe_id": "123456",
                "fields_attributes": [
                    {"field_id": "nome", "field_value": client.nome},
                    {"field_id": "email", "field_value": client.email},
                    {"field_id": "patrimonio", "field_value": str(client.valor_patrimonio)}
                ]
            }
        }
        return json.dumps(payload)

    def simulate_update_card_field(self, client: Client) -> str:
        # Estrutura exata para atualizar os campos do card no Pipefy
        payload = {
            "query": UPDATE_CARD_FIELD_MUTATION,
            "variables": {
                "card_id": "card_456",
                "field_id": "prioridade_status",
                "new_value": [client.status, client.prioridade]
            }
        }
        return json.dumps(payload)
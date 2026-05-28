# Arquivo responsável por definir os contratos (interfaces) 
# que as camadas externas devem implementar.


from abc import ABC, abstractmethod
from typing import Optional
from domain.entities import Client, WebhookEvent

class ClientRepositoryInterface(ABC):
    @abstractmethod
    def save(self, client: Client) -> Client:
        pass

    @abstractmethod
    def get_by_email(self, email: str) -> Optional[Client]:
        pass

    @abstractmethod
    def update(self, client: Client) -> Client:
        pass

class WebhookEventRepositoryInterface(ABC):
    @abstractmethod
    def exists(self, event_id: str) -> bool:
        pass
        
    @abstractmethod
    def save(self, event: WebhookEvent) -> WebhookEvent:
        pass

class PipefyServiceInterface(ABC):
    @abstractmethod
    def simulate_create_card(self, client: Client) -> str:
        pass

    @abstractmethod
    def simulate_update_card_field(self, client: Client) -> str:
        pass
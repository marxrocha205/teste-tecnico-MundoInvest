# Arquivo responsável pela validacao dos dados de entrada do Webhook usando Pydantic.

from pydantic import BaseModel, EmailStr

class WebhookRequest(BaseModel):
    event_id: str
    card_id: str
    cliente_email: EmailStr
    timestamp: str
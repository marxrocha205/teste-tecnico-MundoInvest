# Arquivo responsável pela validacao dos dados de entrada e 
# saida de Clientes usando Pydantic.

from pydantic import BaseModel, EmailStr, ConfigDict

class ClientCreateRequest(BaseModel):
    cliente_nome: str
    cliente_email: EmailStr
    tipo_solicitacao: str
    valor_patrimonio: float

class ClientResponse(BaseModel):
    id: int
    nome: str
    email: EmailStr
    tipo_solicitacao: str
    valor_patrimonio: float
    status: str
    prioridade: str | None = None

    model_config = ConfigDict(from_attributes=True)
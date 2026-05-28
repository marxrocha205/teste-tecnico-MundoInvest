# Arquivo responsável pelo registro das rotas de Clientes.

from fastapi import APIRouter, Depends, status
from presentation.schemas.client_schemas import ClientCreateRequest, ClientResponse
from presentation.dependencies import get_create_client_use_case
from use_cases.create_client import CreateClientUseCase

router = APIRouter(prefix="/clientes", tags=["Clientes"])

@router.post("/", response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
def create_client(
    request: ClientCreateRequest, 
    use_case: CreateClientUseCase = Depends(get_create_client_use_case)
):
    client = use_case.execute(
        nome=request.cliente_nome,
        email=request.cliente_email,
        tipo_solicitacao=request.tipo_solicitacao,
        valor_patrimonio=request.valor_patrimonio
    )
    return client
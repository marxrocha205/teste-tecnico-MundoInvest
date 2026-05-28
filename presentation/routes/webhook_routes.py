# Arquivo responsável pelo registro das rotas de Webhook.

from fastapi import APIRouter, Depends, HTTPException, status
from presentation.schemas.webhook_schemas import WebhookRequest
from presentation.dependencies import get_process_webhook_use_case
from use_cases.process_webhook import ProcessWebhookUseCase

router = APIRouter(prefix="/webhooks", tags=["Webhooks"])

@router.post("/pipefy/card-updated", status_code=status.HTTP_200_OK)
def process_webhook(
    request: WebhookRequest, 
    use_case: ProcessWebhookUseCase = Depends(get_process_webhook_use_case)
):
    try:
        processed = use_case.execute(
            event_id=request.event_id,
            card_id=request.card_id,
            cliente_email=request.cliente_email,
            timestamp=request.timestamp
        )
        if not processed:
            return {"message": "Evento duplicado. Ignorado por idempotência."}
        return {"message": "Webhook processado com sucesso e status atualizado para Processado."}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
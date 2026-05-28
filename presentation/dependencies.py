# Arquivo responsável pela injecao de dependencias (DI) do FastAPI.

from fastapi import Depends
from sqlalchemy.orm import Session
from infrastructure.database.connection import get_db
from infrastructure.database.repositories import SQLAlchemyClientRepository, SQLAlchemyWebhookEventRepository
from infrastructure.pipefy.service import MockPipefyService
from use_cases.create_client import CreateClientUseCase
from use_cases.process_webhook import ProcessWebhookUseCase

def get_create_client_use_case(db: Session = Depends(get_db)) -> CreateClientUseCase:
    client_repo = SQLAlchemyClientRepository(db)
    pipefy_service = MockPipefyService()
    return CreateClientUseCase(client_repo, pipefy_service)

def get_process_webhook_use_case(db: Session = Depends(get_db)) -> ProcessWebhookUseCase:
    client_repo = SQLAlchemyClientRepository(db)
    webhook_repo = SQLAlchemyWebhookEventRepository(db)
    pipefy_service = MockPipefyService()
    return ProcessWebhookUseCase(client_repo, webhook_repo, pipefy_service)
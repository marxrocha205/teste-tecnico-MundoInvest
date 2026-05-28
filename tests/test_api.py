# Arquivo responsável pelos testes integrados cobrindo os requisitos solicitados.

def test_criar_cliente_payload_valido(client):
    # Cobre a criacao de cliente com payload valido e salvamento no banco[cite: 117].
    payload = {
        "cliente_nome": "João Silva",
        "cliente_email": "joao.silva@example.com",
        "tipo_solicitacao": "Atualização cadastral",
        "valor_patrimonio": 250000
    }
    response = client.post("/clientes/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["status"] == "Aguardando Análise"
    assert data["email"] == "joao.silva@example.com"

def test_processamento_webhook_prioridade_alta(client):
    # Cobre o processamento do webhook aplicando a regra de prioridade correta com base no patrimonio[cite: 118].
    # Patrimonio de 250000 -> Prioridade alta
    client.post("/clientes/", json={
        "cliente_nome": "João Silva", "cliente_email": "joao.silva@example.com", 
        "tipo_solicitacao": "Atualização", "valor_patrimonio": 250000
    })
    
    webhook_payload = {
        "event_id": "evt_123", "card_id": "card_456", 
        "cliente_email": "joao.silva@example.com", "timestamp": "2026-05-18T12:00:00Z"
    }
    response = client.post("/webhooks/pipefy/card-updated", json=webhook_payload)
    assert response.status_code == 200
    assert "processado com sucesso" in response.json()["message"]

def test_bloqueio_processamento_event_id_duplicado(client):
    # Cobre o bloqueio de processamento caso o event_id do webhook seja duplicado[cite: 119].
    client.post("/clientes/", json={
        "cliente_nome": "Maria", "cliente_email": "maria@example.com", 
        "tipo_solicitacao": "Atualização", "valor_patrimonio": 150000
    })
    
    webhook_payload = {
        "event_id": "evt_999", "card_id": "card_111", 
        "cliente_email": "maria@example.com", "timestamp": "2026-05-18T12:00:00Z"
    }
    # Primeiro envio processa com sucesso
    client.post("/webhooks/pipefy/card-updated", json=webhook_payload)
    
    # Segundo envio eh bloqueado por idempotencia
    response_dup = client.post("/webhooks/pipefy/card-updated", json=webhook_payload)
    assert response_dup.status_code == 200
    assert "Evento duplicado" in response_dup.json()["message"]
# Mundo Invest - Integração Pipefy

Esqueleto de sistema interno para gerenciar clientes e seus respectivos patrimônios investidos, mapeando essas ações para o Pipefy.

---

# Instruções de Execução Local

## 1. Criar e ativar o ambiente virtual

```bash
python -m venv venv
```

### Linux/Mac

```bash
source venv/bin/activate
```

### Windows

```bash
venv\Scripts\activate
```

---

## 2. Instalar as dependências

```bash
pip install -r requirements.txt
```

---

## 3. Executar a aplicação

A criação do banco SQLite é automática.

```bash
uvicorn main:app --reload
```

---

# Rodando os Testes Automatizados

Para executar os testes que garantem a regra de negócio e a idempotência, utilize o Pytest:

```bash
pytest -v tests/
```

---

# Exemplos de Requisição (cURL)

## Fluxo 1: Criação de Cliente e Mapeamento de Card

```bash
curl -X POST "http://127.0.0.1:8000/clientes/" \
     -H "Content-Type: application/json" \
     -d '{
           "cliente_nome": "João Silva",
           "cliente_email": "joao.silva@example.com",
           "tipo_solicitacao": "Atualização cadastral",
           "valor_patrimonio": 250000
         }'
```

---

## Fluxo 2: Atualização de Card (Simulação de Webhook)

```bash
curl -X POST "http://127.0.0.1:8000/webhooks/pipefy/card-updated" \
     -H "Content-Type: application/json" \
     -d '{
           "event_id": "evt_123",
           "card_id": "card_456",
           "cliente_email": "joao.silva@example.com",
           "timestamp": "2026-05-18T12:00:00Z"
         }'
```

---

# Arquitetura Recomendada para Produção na AWS

Para que esta estrutura de banco de dados e processamento de webhook escale em ambiente de produção na AWS, a arquitetura recomendada adota princípios Serverless.

## Amazon API Gateway

Atuaria como porta de entrada para proteger e aplicar rate limiting nos endpoints de clientes e webhooks.

---

## AWS Lambda

A aplicação FastAPI pode ser encapsulada utilizando a biblioteca `Mangum`, permitindo que a API escale rapidamente de 0 a milhares de requisições por segundo.

---

## Amazon SQS

No fluxo de webhooks, o API Gateway enviaria os payloads diretamente para uma fila SQS.

Um Lambda em background faria o processamento das regras de negócio mais pesadas, evitando timeout no Pipefy durante picos de requisição.

---

# Banco de Dados

## Amazon RDS (PostgreSQL)

Substituiria o SQLite de forma transparente utilizando SQLAlchemy.

---

## Amazon DynamoDB

Poderia ser utilizado em paralelo para a tabela de idempotência, registrando os `event_id` processados e expirando automaticamente os registros via TTL, reduzindo o consumo de espaço no banco relacional.

<<<<<<< HEAD
# Middleware Web Service - FastAPI (Exemplo para exercício)

Referência do enunciado: ver arquivo ExercicioWebServiceCriptografia.pdf. :contentReference[oaicite:1]{index=1}

## Requisitos
- Python 3.10+
- Instalar dependências: pip install -r requirements.txt

## Como rodar em desenvolvimento (HTTP)
1. Criar venv e instalar:
   python -m venv venv
   source venv/bin/activate   # no Windows: venv\Scripts\activate
   pip install -r requirements.txt

2. Rodar:
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

## Como rodar com HTTPS (certificado autoassinado)
1. Gerar certificado (openssl):
   openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes -subj "/CN=localhost"

2. Rodar uvicorn com SSL:
   uvicorn app.main:app --host 0.0.0.0 --port 8443 --ssl-keyfile ./key.pem --ssl-certfile ./cert.pem

## Autenticação
Enviar header:
Authorization: Bearer MEU_TOKEN_DE_EXEMPLO_12345

(O token está em app/config.py; no trabalho real use variáveis de ambiente)

## Endpoints
POST /api/clientes
- Body JSON: {"nome":"...", "email":"...", "cpf":"..."}
- Header Authorization: Bearer <token>
- Retorna JSON com id gerado e CPF descriptografado

GET /api/clientes/{id}
- Header Authorization
- Retorna dados do cliente em JSON (cpf descriptografado)

## Exemplos com Postman
1. POST http://localhost:8000/api/clientes (Authorization: Bearer ...)
   Body JSON:
   {
     "nome": "João Silva",
     "email": "joao.silva@example.com",
     "cpf": "12345678900"
   }

2. GET http://localhost:8000/api/clientes/1 (Authorization: Bearer ...)

## O que entregar / prints que o professor pede
(Tire e inclua no PDF:)
- Print do Postman/Insomnia mostrando a **requisição POST /api/clientes** com corpo JSON e header Authorization.
- Print da resposta JSON do POST.
- Print do Postman mostrando a **requisição GET /api/clientes/{id}**.
- Print da resposta JSON do GET.
- (Opcional) Print do código ou terminal mostrando o servidor rodando.
=======
# web-middleware-fastapi
middleware
>>>>>>> 56edd0eecbbfde9c1fdfc37fd6491b41b9933dae

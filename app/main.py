from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.responses import JSONResponse
from app.schemas import ClienteCreate
from app.xml_utils import dict_to_xml, xml_to_dict
from app.crypto import encrypt_aes_cbc, decrypt_aes_cbc
from app import legacy_sim
import base64

# TOKEN CONFIGURADO
API_TOKEN = "MEU_TOKEN_DE_EXEMPLO_12345"

# --- CONFIG SWAGGER COM AUTENTICAÇÃO ---
bearer_scheme = HTTPBearer()

app = FastAPI(
    title="Middleware Web Service - Exemplo (FastAPI)",
    description="API REST que converte JSON ↔ XML e criptografa dados.",
    version="1.0.0",
    swagger_ui_parameters={"defaultModelsExpandDepth": -1},
)

# --- FUNÇÃO QUE VALIDA O TOKEN ---
def check_token(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)):
    token = credentials.credentials
    if token != API_TOKEN:
        raise HTTPException(status_code=403, detail="Invalid token")
    return token

# --- POST /api/clientes ---
@app.post("/api/clientes")
async def cadastrar_cliente(
    cliente: ClienteCreate,
    token: str = Depends(check_token)
):
    # Criptografar CPF
    cpf_encrypted = encrypt_aes_cbc(cliente.cpf.encode())
    cpf_b64 = base64.b64encode(cpf_encrypted).decode()

    # Montar XML
    cadastro_dict = {
        "Cadastro": {
            "Nome": cliente.nome,
            "Email": cliente.email,
            "CPF": cpf_b64
        }
    }

    xml_req = dict_to_xml(cadastro_dict["Cadastro"], root_name="Cadastro")

    xml_resp = legacy_sim.process_cadastro(xml_req)

    resp_dict = xml_to_dict(xml_resp).get("Resposta", {})

    # Descriptografar CPF
    cpf_resp_b64 = resp_dict.get("CPF")
    cpf_resp = decrypt_aes_cbc(base64.b64decode(cpf_resp_b64)).decode()

    return {
        "status": "success",
        "id": resp_dict.get("Id"),
        "nome": resp_dict.get("Nome"),
        "email": resp_dict.get("Email"),
        "cpf": cpf_resp
    }

# --- GET /api/clientes/{id} ---
@app.get("/api/clientes/{cliente_id}")
async def consultar_cliente(cliente_id: str, token: str = Depends(check_token)):
    consulta = {"Consulta": {"Id": cliente_id}}

    xml_req = dict_to_xml(consulta["Consulta"], root_name="Consulta")
    xml_resp = legacy_sim.process_consulta(xml_req)

    resp_dict = xml_to_dict(xml_resp).get("Resposta", {})

    if resp_dict.get("Status") != "OK":
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    cpf_resp_b64 = resp_dict.get("CPF")
    cpf_plain = decrypt_aes_cbc(base64.b64decode(cpf_resp_b64)).decode()

    return {
        "id": resp_dict.get("Id"),
        "nome": resp_dict.get("Nome"),
        "email": resp_dict.get("Email"),
        "cpf": cpf_plain
    }

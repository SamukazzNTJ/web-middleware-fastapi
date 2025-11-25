# Simula o sistema legado (não exposto na internet).
# Recebe XML (string), espera CPF criptografado (base64 bytes) dentro do XML
# Retorna XML criptografado de resposta.

from app.crypto import encrypt_aes_cbc, decrypt_aes_cbc
import base64
from app.xml_utils import xml_to_dict, dict_to_xml

# banco simples in-memory
_DB = {}

def process_cadastro(xml_str: str) -> str:
    doc = xml_to_dict(xml_str)
    # estrutura esperada: <Cadastro><Nome>..</Nome><Email>..</Email><CPF>base64..</CPF></Cadastro>
    cadastro = doc.get("Cadastro", {})
    nome = cadastro.get("Nome")
    email = cadastro.get("Email")
    cpf_enc_b64 = cadastro.get("CPF")
    cpf_bytes = base64.b64decode(cpf_enc_b64)
    cpf = decrypt_aes_cbc(cpf_bytes).decode("utf-8")
    # gerar id simples
    new_id = str(len(_DB) + 1)
    _DB[new_id] = {"id": new_id, "nome": nome, "email": email, "cpf": cpf}
    # montar resposta e criptografar CPF de volta na resposta
    resp = {
        "Resposta": {
            "Status": "OK",
            "Id": new_id,
            "Nome": nome,
            "Email": email,
            "CPF": base64.b64encode(encrypt_aes_cbc(cpf.encode())).decode()
        }
    }
    return dict_to_xml(resp, root_name="Resposta")

def process_consulta(xml_str: str) -> str:
    doc = xml_to_dict(xml_str)
    consulta = doc.get("Consulta", {})
    id_req = consulta.get("Id")
    rec = _DB.get(id_req)
    if not rec:
        resp = {"Resposta": {"Status": "NOT_FOUND", "Id": id_req}}
        return dict_to_xml(resp, root_name="Resposta")
    cpf_enc_b64 = base64.b64encode(encrypt_aes_cbc(rec["cpf"].encode())).decode()
    resp = {
        "Resposta": {
            "Status": "OK",
            "Id": rec["id"],
            "Nome": rec["nome"],
            "Email": rec["email"],
            "CPF": cpf_enc_b64
        }
    }
    return dict_to_xml(resp, root_name="Resposta")

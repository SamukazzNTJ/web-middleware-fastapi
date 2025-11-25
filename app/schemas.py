from pydantic import BaseModel, EmailStr

class ClienteCreate(BaseModel):
    nome: str
    email: EmailStr
    cpf: str

class ClienteOut(BaseModel):
    id: str
    nome: str
    email: EmailStr
    cpf: str

from fastapi_csrf_protect import CsrfProtect
from pydantic import BaseModel, ConfigDict

class ContactForm(BaseModel):
    name:str
    email:str
    subject:str
    message:str


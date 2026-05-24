import os
from fastapi import FastAPI, Request,Form,Depends,HTTPException,status
from fastapi.responses import HTMLResponse,RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi_csrf_protect import CsrfProtect
from fastapi_csrf_protect.exceptions import CsrfProtectError
from app.models.model import ContactForm
from pydantic import BaseModel

app = FastAPI()


templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
@app.get("/",response_class=HTMLResponse,name="root")
async def root (request: Request):
    return templates.TemplateResponse(request=request,name="index.html")

@app.get("/about",response_class=HTMLResponse,name="about")
async def about (request: Request):
    return templates.TemplateResponse(request=request,name="about.html")

@app.get("/contact",response_class=HTMLResponse,name="contact")
async def contact (request: Request):
    return templates.TemplateResponse(request=request,name="contact.html") 

@app.get("/services",response_class=HTMLResponse,name="services")
async def services (request: Request):
    return templates.TemplateResponse(request=request,name="services.html")

@app.get("/blog",response_class=HTMLResponse,name="blog")
async def blog (request: Request):
    return templates.TemplateResponse(request=request,name="news.html")

@app.get("/login",response_class=HTMLResponse,name="login")
async def login (request: Request):
    return templates.TemplateResponse(request=request,name="login.html")
@app.get("/register",response_class=HTMLResponse,name="register")
async def register (request: Request):
    return templates.TemplateResponse(request=request,name="register.html")

@app.get("/whatsapp",response_class=HTMLResponse,name="whatsapp")
async def whatsapp (request: Request):
    return RedirectResponse(url="https://wa.me/254115870999?text=Hello%20Voltex%20Technologies%20Support%2C%20I%20need%20assistance%20with%20your%20services.",status_code=303)
@app.post("/register",response_class=HTMLResponse,name="create_account")
async def create_account (request: Request, username:str = Form(...), email:str = Form(...), password:str = Form(...)):
    print(f"Username: {username}, Email: {email}, Password: {password}")
    return RedirectResponse(url="/login?registered=true",status_code=303)

@app.post("/login",response_class=HTMLResponse,name="authenticate")
async def authenticate (request: Request, username:str = Form(...), password:str = Form(...)):
    print(f"Username: {username}, Password: {password}")
    return RedirectResponse(url="/login?success=true",status_code=303)

@app.post("/contact",response_class=HTMLResponse,name="submit_contact")
async def submit_contact (request: Request, name:str = Form(...), email:str = Form(...), subject:str = Form(...), message:str = Form(...)):
    print(f"Name: {name}, Email: {email}, Subject: {subject}, Message: {message}")
    return RedirectResponse(url="/contact?success=true",status_code=303)
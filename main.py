from fastapi import FastAPI, Request, Depends
from routers import auth, deals, products, profile
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from repositories.user_repositories import ProductRepository
templates=Jinja2Templates(directory="templates")
from dependencies import get_repo, get_current_user
app = FastAPI()

app.include_router(auth.router)
app.include_router(profile.router)
app.include_router(products.router)
app.include_router(deals.router)

@app.get("/", response_class=HTMLResponse)
def main_page(request: Request, session = Depends(get_repo)):
    repo = ProductRepository(session)
    products = repo.get_all_products()

    return templates.TemplateResponse(request=request, name="main.html", context={'products': products})

@app.get("/for_smart", response_class=HTMLResponse)
def error(request: Request):
    return templates.TemplateResponse(request=request, name='error.html')

from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from repositories.user_repositories import ProductRepository
from dependencies import get_repo, get_current_user
from fastapi.templating import Jinja2Templates 

router = APIRouter(prefix='/product')
templates = Jinja2Templates(directory='templates')

@router.get('/{product_id}', response_class=HTMLResponse)
def product_card(request: Request, product_id: int,  user_data = Depends(get_current_user), session = Depends(get_repo)):
    role = user_data['role']
    user_id = user_data['user_id']
    repo = ProductRepository(session)

    product = repo.get_product(product_id)
    return templates.TemplateResponse(request=request, name='product.html', context={'user_id': user_id, 'role': role, 'product': product, 'seller': product.seller})

@router.get('/{product_id}/settings', response_class=HTMLResponse)
def product_settings(request: Request, product_id: int, user_data = Depends(get_current_user), session = Depends(get_repo)):
    role = user_data['role']
    user_id = user_data['user_id']
    repo = ProductRepository(session)

    product = repo.get_product(product_id)
    return templates.TemplateResponse(request=request, name='settings_product.html', context={'user_id': user_id, 'role': role, 'product': product, 'seller': product.seller})



 


from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from repositories.user_repositories import ProductRepository
from dependencies import get_repo, get_current_user
from fastapi.templating import Jinja2Templates 

router = APIRouter(prefix='/product')
templates = Jinja2Templates(directory='templates')

#ПРЕДСТАВЛЕНИЕ ТОВАРА
@router.get('/{product_id}', response_class=HTMLResponse)
def product_card(request: Request, product_id: int,  user_data = Depends(get_current_user), session = Depends(get_repo)):
    role = user_data['role']
    user_id = user_data['user_id']
    repo = ProductRepository(session)

    product = repo.get_product(product_id)
    return templates.TemplateResponse(request=request, name='product.html', context={'user_id': user_id, 'role': role, 'product': product, 'seller': product.seller})

#НАСТРОЙКИ ТОВАРА
@router.get('/{product_id}/settings', response_class=HTMLResponse)
def product_settings(request: Request, product_id: int, user_data = Depends(get_current_user), session = Depends(get_repo)):
    role = user_data['role']
    user_id = user_data['user_id']
    repo = ProductRepository(session)

    product = repo.get_product(product_id)
    if product.seller_id == user_id and role == 'seller':
        return templates.TemplateResponse(request=request, name='settings_product.html', context={'user_id': user_id, 'role': role, 'product': product, 'seller': product.seller})
    else:
        return RedirectResponse(url="/for_smart", status_code=303)

#ИЗМЕНЕНИЕ НАЗВАНИЯ ТОВАРА
@router.get('/{product_id}/settings/change_name', response_class=HTMLResponse)
def change_product_name(request: Request, product_id: int, user_data = Depends(get_current_user), session = Depends(get_repo)):
    repo = ProductRepository(session)
    user_id = user_data['user_id']
    role = user_data['role']

    product = repo.get_product(product_id)

    if product.seller_id == user_id and role == 'seller':
        return templates.TemplateResponse(request=request, name='change_product_name.html', context={'product': product})
    else:
        return RedirectResponse(url='/for_smart', status_code=303)

@router.post('/{product_id}/settings/change_name_confirm')
def confirm_change_product_name(product_id: int, new_name: str = Form(...), user = Depends(get_current_user), session = Depends(get_repo)):
    repo = ProductRepository(session)
    user_id = user['user_id']
    role = user['role']
    product = repo.get_product(product_id)

    if product.seller_id == user_id and role == 'seller':
        repo.change_name(product_id, new_name)
        return RedirectResponse(url=f'/product/{product_id}', status_code=303)
    else:
        return RedirectResponse(url='/for_smart')

#ИЗМЕНЕНИЕ ОПИСАНИЯ ТОВАРА
@router.get('/{product_id}/settings/change_description', response_class=HTMLResponse)
def change_product_description(request: Request, product_id: int, user_data = Depends(get_current_user), session = Depends(get_repo)):
    repo = ProductRepository(session)
    user_id = user_data['user_id']
    role = user_data['role']
    product = repo.get_product(product_id)
    if product.seller_id == user_id and role == 'seller':
        return templates.TemplateResponse(request=request, name='change_product_description.html', context={'product': product})
    else:
        return RedirectResponse(url='for_smart', status_code=303)
    
@router.post('/{product_id}/settings/change_description_confirm')
def confirm_change_product_description(product_id: int, new_description: str = Form(...), user = Depends(get_current_user), session = Depends(get_repo)):
    repo = ProductRepository(session)
    product = repo.get_product(product_id)
    user_id = user['user_id']
    role = user['role']

    if product.seller_id == user_id and role == 'seller':
        repo.change_description(product_id, new_description)
        return RedirectResponse(url=f'/product/{product_id}', status_code=303)
    else:
        return RedirectResponse(url='/for_smart', status_code=303)
    
#ИЗМЕНЕНИЕ ЦЕНЫ ТОВАРА
@router.get('/{product_id}/settings/change_price', response_class=HTMLResponse)
def change_product_price(request: Request, product_id: int, user_data = Depends(get_current_user), session = Depends(get_repo)):
    repo = ProductRepository(session)
    product = repo.get_product(product_id)
    user_id = user_data['user_id']
    role = user_data['role']

    if product.seller_id == user_id and role == 'seller':
        return templates.TemplateResponse(request=request, name='change_product_price.html', context={'product': product})
    else:
        return RedirectResponse(url='/for_smart', status_code=303)
    
@router.post('/{product_id}/settings/change_price_confirm')
def confirm_change_product_price(product_id: int, new_price: str = Form(...), user = Depends(get_current_user), session = Depends(get_repo)):
    repo = ProductRepository(session)
    product = repo.get_product(product_id)
    user_id = user['user_id']
    role = user['role']

    if product.seller_id == user_id and role == 'seller':
        repo.change_price(product_id, new_price)
        return RedirectResponse(url=f'/product/{product_id}', status_code=303)
    else:
        return RedirectResponse(url="/for_smart", status_code=303)
    
#УДАЛЕНИЕ ТОВАРА
@router.get('/{product_id}/settings/delete_product', response_class=HTMLResponse)
def delete_product(request: Request, product_id: int, user_data = Depends(get_current_user), session = Depends(get_repo)):
    repo = ProductRepository(session)
    product = repo.get_product(product_id)
    user_id = user_data['user_id']
    role = user_data['role']
    if product.seller_id == user_id and role == 'seller':
        return templates.TemplateResponse(request=request, name='delete_product.html', context={'product_id': product_id})
    else:
        return RedirectResponse(url='/for_smart', status_code=303)
    
@router.post('/{product_id}/settings/delete_product_confirm')
def confirm_delete_product(product_id: int, user = Depends(get_current_user), session = Depends(get_repo)):
    repo = ProductRepository(session)
    user_id = user['user_id']
    role = user['role']
    product = repo.get_product(product_id)

    if product.seller_id == user_id and role == 'seller':
        repo.delete_product(product_id)
        return RedirectResponse(url=f'/profile/', status_code=303)
    else:
        return RedirectResponse(url='/for_smart', status_code=303)

#ИЗМЕНЕНИЕ СТАТУСА ТОВАРА
@router.get('/{product_id}/settings/change_product_status', response_class=HTMLResponse)
def change_product_status(request: Request, product_id: int, user_data = Depends(get_current_user), session = Depends(get_repo)):
    repo = ProductRepository(session)
    product = repo.get_product(product_id)
    user_id = user_data['user_id']
    role = user_data['role']

    if product.seller_id == user_id and role == 'seller':
        return templates.TemplateResponse(request=request, name='change_product_status.html', context={'product': product})
    else:
        return RedirectResponse(url='/for_smart', status_code=303)

@router.post('/{product_id}/settings/confirm_change_product_status')
def confirm_change_product_status(product_id: int, user = Depends(get_current_user), session = Depends(get_repo)):
    repo = ProductRepository(session)
    product = repo.get_product(product_id)
    user_id = user['user_id']
    role = user['role']

    if product.seller_id == user_id and role == 'seller':
        repo.change_status(product_id)
        return RedirectResponse(url=f'/product/{product_id}/settings', status_code=303)
    else:
        return RedirectResponse(url='/for_smart', status_code=303)
from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from repositories.user_repositories import DealRepositorie, ProductRepository
from dependencies import get_repo, get_current_user
from fastapi.templating import Jinja2Templates 

router = APIRouter(prefix='/deal')
templates = Jinja2Templates(directory='templates')

@router.get('/{deal_id}', response_class=HTMLResponse)
def get_deal(request: Request, deal_id: int, session = Depends(get_repo), user = Depends(get_current_user)):
    role = user['role']
    user_id = user['user_id']

    repo = DealRepositorie(session)

    deal = repo.get_deal(deal_id)
    if deal.client_id == user_id or deal.seller_id == user_id:
        return templates.TemplateResponse(request=request, name='deal.html', context={'role': role, 'deal': deal, 'product': deal.product, 'client': deal.client, 'seller': deal.seller})
    else:
        return RedirectResponse(url='/for_smart', status_code=303)
    
@router.get('/creating/seller/{seller_id}/product/{product_id}/client/{client_id}', response_class=HTMLResponse)
def create_deal(request: Request, product_id: int, seller_id: int, client_id: int, session = Depends(get_repo), user = Depends(get_current_user)):
    user_id = user['user_id']
    role = user['role']

    repo = ProductRepository(session)
    product = repo.get_product(product_id)
    if role == 'client' and product.status == True : 
        return templates.TemplateResponse(request=request, name='create_deal.html', context={'product': product, 'seller': product.seller, 'client_id': user_id})
    else:
        return RedirectResponse(url='/for_smart', status_code=303)
@router.post('/creating/seller/{seller_id}/product/{product_id}/client/{client_id}/confirm', response_class=RedirectResponse)
def create_deal_confirm(request: Request, seller_id: int, product_id: int, client_id: int, session = Depends(get_repo), user = Depends(get_current_user)):
    repo = DealRepositorie(session)
    repo.create_deal(client_id, product_id, seller_id)
    deal_id = repo.get_deal_other(product_id, seller_id, client_id)
    return RedirectResponse(url=f'/deal/{deal_id}', status_code=303)

@router.get('/{deal_id}/cancel', response_class=HTMLResponse)
def cancel_deal(request: Request, deal_id: int, user = Depends(get_current_user)):
    role = user['role']

    return templates.TemplateResponse(request=request, name='cancel_deal.html', context = {'role': role, 'deal_id': deal_id})

@router.post('/{deal_id}/cancel/confirm', response_class=RedirectResponse)
def confirm_cancel_deal(deal_id: int, user = Depends(get_current_user), session = Depends(get_repo)):
    role = user['role']
    user_id = user['user_id']

    repo = DealRepositorie(session)
    deal = repo.get_deal(deal_id)

    if role == 'seller' and user_id == deal.seller_id:
         repo.cancel_by_seller(deal_id)
    elif role == 'client' and user_id == deal.client_id:
         repo.cancel_by_client(deal_id)
    else:
        return RedirectResponse(url='/for_smart', status_code=303)
    return RedirectResponse(url=f"/deal/{deal_id}", status_code = 303)

@router.get('/{deal_id}/commit_deal', response_class=RedirectResponse)
def commit_deal(request: Request, deal_id: int, user = Depends(get_current_user)):
    role = user['role']
    return templates.TemplateResponse(request=request, name='commit_deal.html', context = {'role': role, 'deal_id': deal_id})

@router.post('/{deal_id}/commit_deal/confirm', response_class=RedirectResponse)
def confirm_commit_deal(deal_id: int, user = Depends(get_current_user), session = Depends(get_repo)):
    role = user['role']
    user_id = user['user_id']
    repo = DealRepositorie(session)
    deal = repo.get_deal(deal_id)

    if role == 'seller' and deal.seller_id == user_id:
        repo.finish_deal(deal_id)
    else:
        return RedirectResponse(url='/for_smart', status_code=303)
    return RedirectResponse(url=f'/deal/{deal_id}', status_code=303)



         





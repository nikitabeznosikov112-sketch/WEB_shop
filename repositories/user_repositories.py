from database import Seller, Product, Deal, Client, Chat, Message
from sqlalchemy.orm import Session
from werkzeug.security import generate_password_hash, check_password_hash
from jose import jwt
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = "HS256"


    
class SellerRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, id: int):
        return self.session.query(Seller).filter_by(id=id).first()

    def registrate(self, name: str, surname: str, login: str, password: str):
        if len(password) < 10:
            return None
        if self.session.query(Seller).filter_by(login=login).first():
            return None            
        hashed_password = generate_password_hash(password)
        user = Seller(name=name, surname=surname, login=login, password_hash=hashed_password)
        self.session.add(user)
        try:
            self.session.commit()
            return user
        except Exception as e:
            self.session.rollback()
            return None

    def login(self, login: str, password: str):
        user = self.session.query(Seller).filter_by(login=login).first()
        if not user:
            return None
        if not check_password_hash(user.password_hash, password):
            return None

        payload = {
            "sub": str(user.id),
            "role": "seller",
            "exp": datetime.utcnow() + timedelta(hours=24)
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

        return {"user": user, "access_token": token, "token_type": "bearer"}

    def change_password(self, user_id,  password, new_password):
        if password == new_password:
            return {'error': 'Новый пароль не должен совпадать со старым'}
        if len(new_password) < 8:
            return {'error': 'Пароль слишком слабый'}
        user = self.session.query(Seller).filter_by(id=user_id).first()
        if not check_password_hash(user.password_hash, password):
            return {'error': 'Пароль неправильный'}
        user.password_hash = generate_password_hash(new_password)
        try:
            self.session.commit()
            return {'success': 'Пароль сменен'}
        except Exception as e:
            self.session.rollback()
            return {'error': 'Непридведенная ошибка, повторите позже'}
        
    def create_product(self, id: int, name: str, description: str, price: int, ):
        product = Product(seller_id=id, name=name, description=description, price=price)
        self.session.add(product)
        try:
            self.session.commit()
            return product
        except Exception as e:
            self.session.rollback()
            return False
        
    def get_products(self, id: int):
        products = self.session.query(Product).filter_by(seller_id=id).all()
        if not products:
            return False
        return products

    def get_active_deals(self, id: int):
        deals = self.session.query(Deal).filter_by(seller_id=id, active=True).all()
        if not deals:
            return False
        return deals

    def get_completed_deals(self, id: int):
        deals = self.session.query(Deal).filter_by(seller_id=id, status=True).all()
        return deals

    def get_canceled_deals(self, id: int):
        deals = self.session.query(Deal).filter_by(seller_id=id, active=False, status=False).all()
        return deals
    def delete_account(self, id: int):
        user = self.session.query(Seller).filter_by(id=id).first()
        self.session.delete(user)
        try:
            self.session.commit()
            return True
        except Exception as e:
            return False

    def change_ns(self, id: int, name: str, surname: str):
        user = self.session.query(Seller).filter_by(id=id).first()
        user.name = name
        user.surname = surname
        try:
            self.session.commit()
            return user
        except Exception as e:
            self.session.rollback()
            return False
class ProductRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_product(self, product_id):
        return self.session.query(Product).filter_by(id=product_id).first()
    
    def create_product(self, seller_id: int, name: str, description: str, price: int):
        product = Product(name=name, seller=seller_id, price=price, description=description)
        self.session.add(product)
        try:
            self.session.commit()
            return product
        except Exception as e:
            self.session.rollback()
            return False

    def delete_product(self, id: int):
        product = self.session.query(Product).filter_by(id=id).first()
        self.session.delete(product)
        try:
            self.session.commit()
            return True
        except Exception as e:
            self.session.rollback()
            return False

    def get_all_products(self):
        return self.session.query(Product).filter_by(status=True).all()

    def change_name(self, product_id, new_name):
        product = self.session.query(Product).filter_by(id=product_id).first()
        product.name = new_name
        try:
            self.session.commit()
            return True
        except Exception:
            self.session.rollback()
            return False

    def change_description(self, product_id, new_description):
        product = self.session.query(Product).filter_by(id=product_id).first()
        product.description = new_description
        try:
            self.session.commit()
            return True
        except Exception:
            self.session.rollback()
            return False

    def change_price(self, product_id, new_price):
        product = self.session.query(Product).filter_by(id=product_id).first()
        product.price = new_price
        try:
            self.session.commit()
            return True
        except Exception:
            self.session.rollback()
            return False

    def change_status(self, product_id):
        product = self.session.query(Product).filter_by(id=product_id).first()
        if product.status == True:
            product.status = False
        else:
            product.status = True
        try:
            self.session.commit()
            return True
        except Exception:
            self.session.rollback()
            return False

class ClientRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, id: int):
        return self.session.query(Client).filter_by(id=id).first()

    def registrate(self, name: str, surname: str, login: str, password: str):
        if len(password) < 10:
            return None
        if self.session.query(Client).filter_by(login=login).first():
            return None           
        hashed_password = generate_password_hash(password)
        user = Client(name=name, surname=surname, login=login, password_hash=hashed_password)
        self.session.add(user)
        try:
            self.session.commit()
            return user
        except Exception as e:
            self.session.rollback()
            return None

    def login(self, login: str, password: str):
        user = self.session.query(Client).filter_by(login=login).first()
        if not user:
            return None
        if not check_password_hash(user.password_hash, password):
            return None
        payload = {
            "sub": str(user.id),
            "role": "client",
            "exp": datetime.utcnow() + timedelta(hours=24)
        }
        token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

        return {"user": user, "access_token": token, "token_type": "bearer"}

    def change_password(self, user_id,  password, new_password):
        if password == new_password:
            return {'error': 'Новый пароль не должен совпадать со старым'}
        if len(new_password) < 8:
            return {'error': 'Пароль слишком слабый'}
        user = self.session.query(Client).filter_by(id=user_id).first()
        if not check_password_hash(user.password_hash, password):
            return {'error': 'Пароль неправильный'}
        user.password_hash = generate_password_hash(new_password)
        try:
            self.session.commit()
            return {'success': 'Пароль сменен'}
        except Exception as e:
            self.session.rollback()
            return {'error': 'Непридведенная ошибка, повторите позже'}

    def get_active_deals(self, id: int):
        deals = self.session.query(Deal).filter_by(client_id=id, active=True, status=False).all()
        if not deals:
            return False
        return deals

    def get_completed_deals(self, id: int):
        deals = self.session.query(Deal).filter_by(client_id=id, status=True, active=False).all()
        return deals

    def get_canceled_deals(self, id: int):
        deals = self.session.query(Deal).filter_by(client_id=id, active=False, status=False).all()
        return deals

    def delete_account(self, id: int):
        user = self.session.query(Client).filter_by(id=id).first()
        self.session.delete(user)
        try:
            self.session.commit()
            return True
        except Exception as e:
            return False

    def change_ns(self, id: int, name: str, surname: str):
        user = self.session.query(Client).filter_by(id=id).first()
        user.name = name
        user.surname = surname
        try:
            self.session.commit()
            return user
        except Exception as e:
            self.session.rollback()
            return False

class DealRepositorie:
    def __init__(self, session: Session):
        self.session = session

    def create_deal(self, client_id: int, product_id: int, seller_id: int):
        deal = Deal(seller_id=seller_id, product_id=product_id, client_id=client_id)
        self.session.add(deal)
        try:
            self.session.commit()
            return deal
        except Exception as e:
            return False
        
    def get_deal(self, deal_id):
        return self.session.query(Deal).filter_by(id=deal_id).first()

    def get_deal_other(self, product_id, seller_id, client_id):
        deal = self.session.query(Deal).filter_by(seller_id=seller_id, product_id=product_id, client_id=client_id).first()
        return deal.id
    def cancel_by_client(self, deal_id):
        deal = self.session.query(Deal).filter_by(id=deal_id).first()
        deal.cancelled_by_client = True
        deal.active = False
        product = deal.product
        product.status = False
        try:
            self.session.commit()
            return True
        except Exception:
            self.session.rollback()
            return False

    def cancel_by_seller(self, deal_id):
        deal = self.session.query(Deal).filter_by(id=deal_id).first()
        deal.cancelled_by_seller = True
        deal.active = False
        product = deal.product
        product.status = False
        try:
            self.session.commit()
            return True
        except Exception:
            self.session.rollback()
            return False

    def finish_deal(self, deal_id):
        deal = self.session.query(Deal).filter_by(id=deal_id).first()
        product = deal.product
        product.status = False
        deal.status = True
        deal.active = False
        try:
            self.session.commit()
            return True
        except Exception:
            self.session.rollback()
            return False

class ChatRepositoiry():
    def __init__(self, session: Session):
        self.session = session

    def create_chat(self, theme: str, seller_id: int, client_id: int):
        if self.session.query(Chat).filter_by(theme=theme, seller_id=seller_id, client_id=client_id).first():
            return False
        chat = Chat(theme=theme, seller_id=seller_id, client_id=client_id)
        self.session.add(chat)
        try:
            self.session.commit()
            return True
        except Exception:
            self.session.rollback()
            return False

    def get_chats(self, user_id: int, role: str):
        if role == 'seller':
            return self.session.query(Chat).filter_by(seller_id=user_id).all()
        elif role == 'client':
            return self.session.query(Chat).filter_by(client_id=user_id).all()
        return None
    
    def show_chat(self, chat_id: int):
        chat = self.session.query(Chat).filter_by(id=chat_id).first()
        if not chat:
            return None
        return chat

    def delete_chat(self, chat_id):
        chat = self.session.query(Chat).filter_by(id=chat_id).first()
# from fastapi import Depends, FastAPI, HTTPException
# from database import session, engine
# # schemas = models
# from models import Base
# from schemas import Product, ProductBase
# from sqlalchemy.orm import Session
# import models
# #
# # from awt import authenticate_user, create_access_token
# from fastapi.security import OAuth2PasswordRequestForm
#
# #
# app = FastAPI()
#
# Base.metadata.create_all(bind=engine)
#
#
# # @app.post("/token")
# # def login(form_data: OAuth2PasswordRequestForm = Depends()):
# #     user= authenticate_user(form_data.username, form_data.password)
# #     if not user:
# #         raise HTTPException(status_code=400, detail="Incorrect username or password")
# #     access_token = create_access_token(data={"sub": user["username"]}
# #                                        ,expires_delta=timedelta(minutes=30))
# #     return {"access_token": access_token, "token_type": "bearer"}
#
#
#
#
#
# # @app.get("/")
# # def read_root():
# #     return "Hello World"
#
# products=[
#     Product(id=1,name="Phone",description="budget phone",price=99,quantity=10),
#     Product(id=2,name="Money",description="money phone",price=199,quantity=7),
#     Product(id=4,name="RAM",description="Gaming phone",price=210,quantity=7)
# ]
#
# def get_db():
#     db=session()
#     try:
#         yield db
#     finally:
#         db.close()
#
#
# def init_db():
#     db=session()
#     count=db.query(models.Product).count()
#
#     if count==0:
#         for product in products:
#             db.add(models.Product(**product.model_dump()))
#
#         db.commit()
#
# init_db()
#
# @app.get("/products")
# def get_all_products(db: Session=Depends(get_db)):
# # def get_all_products():
#     # db= session()
#     # db.query()
#     # return products
#
#     # after adding DB
#     db_products=db.query(models.Product).all()
#     return db_products
#
# @app.get("/product/{id}")
# def get_product_by_id(id: int,db: Session=Depends(get_db)):
#     # for product in products:
#     #     if product.id == id:
#     #         return product
#     # return {"error":"Product not found"}
#
#      # after db
#     db_product=db.query(models.Product).filter(models.Product.id == id).first()
#     if db_product:
#         return db_product
#     raise HTTPException(status_code=404, detail="Product not found")
#
# @app.post("/product")
# def add_product(product: Product, db: Session=Depends(get_db)):
#     # products.append(product)
#     # return product
#
#     # after db
#     db.add(models.Product(**product.model_dump()))
#     db.commit()
#     return product
#
# @app.put("/product")
# def update_product(id:int, product: ProductBase, db:Session=Depends(get_db)):
#     # for i in range(len(products)):
#     #     if products[i].id == id:
#     #         products[i] = product
#     #         return "Product Added Successfully"
#     # return {"error":"Product not found"}\
#
#     # after db
#     db_product = db.query(models.Product).filter(models.Product.id == id).first()
#     if db_product:
#        db_product.name = product.name
#        db_product.description = product.description
#        db_product.price = product.price
#        db_product.quantity = product.quantity
#        db.commit()
#        db.refresh(db_product)
#        return "Product Updated"
#     else:
#         return "Product not found"
#
#
# @app.delete("/product")
# def delete_product(id:int, db:Session=Depends(get_db)):
#     # breakpoint()
#     # for product in products:
#     #     if product.id == id:
#     #         products.remove(product)
#     #         return "Product Deleted Successfully"
#     # return {"error":"Product not found"}
#     db_product = db.query(models.Product).filter(models.Product.id == id).first()
#     if db_product:
#         db.delete(db_product)
#         db.commit()
#         return {"data":"Product Deleted"}
#     else:
#         return {"data":"Product not found"}
#
#
#
import uvicorn
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

from awt import authenticate_user, create_access_token, get_current_user, ACCESS_TOKEN_EXPIRE_MINUTES, ColorInput
from awt import colors

app = FastAPI()


# ####################### JWT Authentication ########################
@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["username"], "role": user["role"]},  # sub = subject (usually username)
        expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}
#
@app.get("/colors")
def get_colors(current_user: dict = Depends(get_current_user)):
    return {
        "user": current_user["username"],
        "colors": colors
    }


@app.post("/colors")
def add_color(input: ColorInput, current_user: dict = Depends(get_current_user)):
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    if input.color in colors:
        raise HTTPException(status_code=400, detail="Color already exists")

    colors.append(input.color)

    return {
        "message": f"Color '{input.color}' added",
        "colors": colors
    }
#  #For debugging API
# if __name__ == "__main__":
#     uvicorn.run("main:app", host="127.0.0.1", port=8081, reload=False)



# ###################### Google Authentication #######################

# from fastapi import FastAPI, Request
# from fastapi.responses import RedirectResponse, JSONResponse
# from starlette.middleware.sessions import SessionMiddleware
# from authlib.integrations.starlette_client import OAuth
# import logging
#
# logger = logging.getLogger("main")
# logging.basicConfig(level=logging.INFO)
#
# app = FastAPI()
#
# # OAuth & session config
# GOOGLE_CLIENT_ID extra= ""
# Here you can write google client and key
#
# app.add_middleware(SessionMiddleware, secret_key=SESSION_SECRET_KEY)
#
# oauth = OAuth()
# oauth.register(
#     name='google',
#     client_id=GOOGLE_CLIENT_ID,
#     client_secret=GOOGLE_CLIENT_SECRET,
#     server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
#     client_kwargs={
#         'scope': 'email openid profile',
#         'redirect_uri': 'http://localhost:8099/auth'
#     }
# )
#
# @app.get("/")
# def home():
#     return {"message": "Welcome, go to /login"}
#
#
# @app.get("/auth", name="auth")
# async def auth(request: Request):
#     try:
#         token = await oauth.google.authorize_access_token(request)
#         logger.info("Token received: %s", token)
#
#         user = None
#
#         # Try to decode id_token first
#         try:
#             user = await oauth.google.parse_id_token(request, token)
#             logger.info("Parsed user from id_token: %s", user)
#         except Exception as e:
#             logger.warning("parse_id_token failed: %s", e)
#
#             # Fallback: use userinfo endpoint
#             resp = await oauth.google.get("userinfo", token=token)
#             user = resp.json()
#             logger.info("Fetched user from userinfo: %s", user)
#
#         # Store user in session
#         request.session["user"] = user
#
#         return RedirectResponse("/products", status_code=303)
#
#     except Exception as e:
#         logger.error("OAuth error: %s", e)
#         return JSONResponse({"error": str(e)}, status_code=500)
#
#
#
# @app.get("/login")
# async def login(request: Request):
#     # print("Routes:", [route.name for route in app.routes])
#     #
#     redirect_uri =   request.url_for("auth")
#     return await oauth.google.authorize_redirect(
#         request,
#         redirect_uri,
#         prompt="consent"  # Optional: force user to always log in
#     )
#
#
# # @app.get("/products")
# # def products(request: Request):
# #     user = request.session.get('user')
# #     if not user:
# #         return RedirectResponse(url="/login")  # Redirect to login if not authenticated
# #
# #     return {
# #         "message": f"Welcome, {user.get('email', 'User')}!"
# #     }
#
# @app.get("/logout")
# def logout(request: Request):
#     request.session.clear()
#     return RedirectResponse(url="/")


# Extra class

# @app.get("/auth", name="auth")
# async def auth(request: Request):
#     try:
#         token = await oauth.google.authorize_access_token(request)
#         logger.info("Token: %s", token)
#
#         user = None
#         try:
#             # Try decoding ID token (if available)
#             user = await oauth.google.parse_id_token(request, token)
#         except Exception as exc:
#             # Fallback: Get userinfo manually
#             logger.warning("parse_id_token failed: %s", exc)
#             resp = await oauth.google.get("userinfo", token=token)
#             user = resp.json()
#
#         logger.info("User info: %s", user)
#
#         # Store user info in session
#         request.session['user'] = user
#
#         # 🔁 Redirect user to /products after successful login
#         return RedirectResponse(url="/products",status_code=303)
#
#     except Exception as e:
#         logger.error("Error in /auth: %s", e)
#         return JSONResponse({"error": str(e)}, status_code=500)
from fastapi import FastAPI
from app.routes.users import router as users_router
from app.routes.products import router as products_router
from app.database import engine
from app.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users_router)
app.include_router(products_router)


@app.get("/")
def root():
    return {"message": "Hello FastAPI!"}


@app.get("/health")
def health():
    return {"status": "ok"}
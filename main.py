from fastapi import FastAPI
from routers import products, users
from fastapi.staticfiles import StaticFiles

# Run:
# uvicorn [class]:[fastapi instance] --reload # autorefresh on save
# uvicorn main:app --reload
# http://localhost:8000/docs    # documentation swagger
# http://localhost:8000/redoc   # documentation redoc

app : FastAPI = FastAPI()

# Routers
app.include_router(products.router)
app.include_router(users.router)
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_model=dict[str,str])
async def root():
    return {"message": "Hello World"}


@app.get("/url")
async def url():
    return {"url": "www.google.com"}

@app.get("/ping")
async def ping():
    return True
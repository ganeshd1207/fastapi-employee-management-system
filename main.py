from fastapi import FastAPI
from routers import employess, users, login

app = FastAPI()


app.include_router(login.router)
app.include_router(employess.router)
app.include_router(users.router)

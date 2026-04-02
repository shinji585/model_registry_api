from fastapi import FastAPI
from routes.router import deploy_model


app = FastAPI()


# agregamos el router a fast api 

app.include_router(deploy_model)
from typing import Optional

from fastapi import APIRouter, Path, Query

from models.model import Model
from services.service import create_model, get_models_service, get_one_model_service, remove_service, update_model_service

deploy_model = APIRouter()


@deploy_model.post("/models")
async def post_model(data: Model) -> dict:
    status = create_model(data=data)
    return {"message": status}

@deploy_model.get("/models")
async def get_all_models(name: Optional[str] = Query(None, max_length=100)) -> dict:
    status = get_models_service() 
    return {"message": status}

@deploy_model.get("/models/{model_id}")
async def read_one_model(model_id: str = Path(...,min_length=3)) -> Optional[dict]:  # noqa: F811
    status = get_one_model_service(model_id=model_id)
    return {"message": status}

@deploy_model.patch("/models/{model_id}")
async def update_model(data: Model, model_id: str = Path(...)) -> dict: 
    status = update_model_service(model_id=model_id,data=data)
    return {"message": status}

@deploy_model.delete("/model/{model_id}")
async def remove(model_id: str = Path(...)) -> dict: 
    status = remove_service(model_id=model_id)
    return {"message": status}

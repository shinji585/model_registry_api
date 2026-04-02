from typing import Optional

from models.model import Model


fake_db: list[Model] = []
def create_model(data: Model) -> dict: 
    fake_db.append(data)
    
    return {"status": "data saved in memory"}

def get_models_service() -> dict: 
    return {"Models": fake_db}

def get_one_model_service(model_id: str) -> Optional[dict]: 
    for model in fake_db: 
        if model.id == model_id:
            return {"Model": model}
    return None 
            

def modify_one_value(model_id: str) -> Optional[Model]: 
    for model in fake_db: 
        if model.id == model_id: 
            return model
    return None

def update_model_service(model_id: str,data: Model) -> dict: 
    for model in fake_db: 
        if model.id == model_id:
            model.name = data.name
            model.status = data.status
            
    return {"new status": fake_db}


def remove_service(model_id: str) -> bool: 
    for model in fake_db: 
        if model.id == model_id: 
            fake_db.remove(model)
            return True
        
    return False
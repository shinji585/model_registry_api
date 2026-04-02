from pydantic import BaseModel, Field
import uuid

from schemas.enums_model import States_enum

class Model(BaseModel): 
    id: uuid.UUID = Field(default_factory=uuid.uuid4)
    name: str = Field(
        ...,
        min_length=3,
        max_length=20,
        pattern=r"^[a-zA-Z0-9_-]+$",
        description="Name of the model",
        examples=["a-zA-Z0-9_-","recommendation-model"]
    )    
    status: States_enum = Field(
        default=States_enum.validated,
        description="behavior of the model at the moment to saved",
        title="State of the model"
    )  
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict

Crop = Literal["Tomato", "Onion", "Potato"]
Language = Literal["en-IN", "hi-IN", "kn-IN", "mr-IN"]
class Context(BaseModel):
    model_config = ConfigDict(allow_inf_nan=False)
    crop: Crop = "Tomato"
    quantity: float = Field(default=500, gt=0, le=1000000)
    market: str = "Kolar"
    costs: dict[str, float] = Field(default_factory=lambda: {"Kolar":500,"Chikkaballapur":900,"Bengaluru":1200})
    offer: float | None = Field(default=None, ge=0, le=1000000)
class Query(BaseModel):
    text: str = Field(min_length=1, max_length=500)
    language: Language = "en-IN"
    context: Context = Field(default_factory=Context)
class CompareRequest(BaseModel):
    context: Context = Field(default_factory=Context)

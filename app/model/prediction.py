from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    cursor_position: int
    paragraph: str


class PredictedItem(BaseModel):
    string: str = Field(description="Predicted words or letter")
    rank: int = Field(description="Ranking of the prediction (lower is better)")


class PredictionResponseLLM(BaseModel):
    predicted: list[PredictedItem]

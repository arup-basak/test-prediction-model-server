from config.gemini import llm
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from model.prediction import PredictionRequest, PredictionResponseLLM
from model.prompts import predict_prompt

load_dotenv()

app = FastAPI()


@app.get("/health")
def root():
    return {"status": "ok"}


@app.post("/prediction")
async def check_prediction(req: PredictionRequest):
    try:
        if req.cursor_position < 0:
            raise HTTPException(
                status_code=400, detail="cursor_position must be non-negative"
            )

        if req.cursor_position > len(req.paragraph):
            raise HTTPException(
                status_code=400,
                detail=f"cursor_position ({req.cursor_position}) exceeds paragraph length ({len(req.paragraph)})",
            )

        text_before = req.paragraph[: req.cursor_position]
        text_after = req.paragraph[req.cursor_position :]

        structured_llm = llm.with_structured_output(PredictionResponseLLM)
        chain = predict_prompt | structured_llm
        result = chain.invoke({"text_before": text_before, "text_after": text_after})

        return result

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

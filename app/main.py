from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from transformers import pipeline
import time, os
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Sentiment Inference", version="1.0.0")

# load model once at startup
MODEL_NAME = os.getenv("MODEL_NAME", "distilbert-base-uncased-finetuned-sst-2-english")
classifier = pipeline("sentiment-analysis", model=MODEL_NAME)

class InferenceRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)

class InferenceResponse(BaseModel):
    label: str
    score: float
    latency_ms: int

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/v1/sentiment", response_model=InferenceResponse)
def sentiment(req: InferenceRequest):
    start = time.time()
    try:
        result = classifier(req.text)[0]
        return InferenceResponse(
            label=result["label"],
            score=float(result["score"]),
            latency_ms=int((time.time() - start) * 1000),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

app.mount("/", StaticFiles(directory="app/static", html=True), name="static")


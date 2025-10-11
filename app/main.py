
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
from typing import List
from .schemas import JDRequest, RankResponse, RankResponseItem
from .parser import extract_text_from_bytes
from .matching import rank_resumes_against_jd
from .extract import summarize_resume

app = FastAPI(title="AI-Powered Resume Screener", version="1.0.0")

@app.get("/")
def root():
    return {"status": "ok", "service": "resume-screener"}

@app.post("/rank", response_model=RankResponse)
async def rank(
    job_title: str = Form(...),
    job_description: str = Form(...),
    files: List[UploadFile] = File(..., description="Upload multiple resumes"),
):
    # Read resumes
    texts, names = [], []
    for f in files:
        data = await f.read()
        text = extract_text_from_bytes(f.filename, data)
        if text and text.strip():
            texts.append(text)
            names.append(f.filename)
    if not texts:
        return JSONResponse(status_code=400, content={"error": "No parsable resumes"})
    # Rank
    ranked = rank_resumes_against_jd(job_description, texts)
    # Build response
    items: List[RankResponseItem] = []
    for idx, score in ranked:
        meta = summarize_resume(texts[idx])
        items.append(
            RankResponseItem(index=idx, filename=names[idx], score=round(float(score), 4), meta=meta)
        )
    return RankResponse(job_title=job_title, results=items)

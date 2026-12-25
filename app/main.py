from contextlib import asynccontextmanager

from fastapi import FastAPI
from pydantic import BaseModel

from diagnoser import diagnose, evidence_ok, get_api_key
from log_utils import extract_with_context


@asynccontextmanager
async def lifespan(app: FastAPI):
    get_api_key()
    yield


app = FastAPI(title="CI Doctor", lifespan=lifespan)


class LogRequest(BaseModel):
    log: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/diagnose")
def diagnose_log(req: LogRequest):
    focused, total = extract_with_context(req.log)
    if not focused:
        return {
            "category": "unknown",
            "root_cause": "No error lines found in the log.",
            "evidence": "",
            "fix": "",
            "confidence": "low",
            "evidence_verified": False,
            "lines_kept": 0,
            "lines_total": total,
        }
    focused_text = "\n".join(focused)
    result = diagnose(focused_text)
    result["evidence_verified"] = evidence_ok(result, focused_text)
    result["lines_kept"] = len(focused)
    result["lines_total"] = total
    return result
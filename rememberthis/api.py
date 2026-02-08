from fastapi import FastAPI
from pydantic import BaseModel

from rememberthis.config import settings
from rememberthis.llm import ask
from rememberthis.store import append_entry, read_entries, read_log

app = FastAPI(title="RememberThis", description="Personal item location tracker API")


class TellRequest(BaseModel):
    message: str


class TellResponse(BaseModel):
    recorded: bool
    message: str


class AskRequest(BaseModel):
    message: str


class AskResponse(BaseModel):
    response: str


class LogResponse(BaseModel):
    entries: list[str]
    count: int


@app.post("/api/v1/tell", response_model=TellResponse)
def tell_endpoint(req: TellRequest) -> TellResponse:
    append_entry(settings.log_file_path, req.message)
    return TellResponse(recorded=True, message=req.message)


@app.post("/api/v1/ask", response_model=AskResponse)
def ask_endpoint(req: AskRequest) -> AskResponse:
    log_content = read_log(settings.log_file_path)
    result = ask(req.message, log_content, settings)
    return AskResponse(response=result.response)


@app.get("/api/v1/log", response_model=LogResponse)
def log_endpoint() -> LogResponse:
    entries = read_entries(settings.log_file_path)
    return LogResponse(entries=entries, count=len(entries))

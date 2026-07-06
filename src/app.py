"""HTTP API for the hosted agent."""

from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel

try:
	from .agent import reply
except ImportError:
	from agent import reply


class ChatRequest(BaseModel):
	message: str


class ChatResponse(BaseModel):
	reply: str


app = FastAPI(title="agentfoundryhosted", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
	return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
	message = request.message.strip()
	if not message:
		raise HTTPException(status_code=400, detail="message is required")

	try:
		response = reply(message)
	except ValueError as exc:
		raise HTTPException(status_code=500, detail=str(exc)) from exc
	except RuntimeError as exc:
		raise HTTPException(status_code=502, detail=str(exc)) from exc

	return ChatResponse(reply=response)
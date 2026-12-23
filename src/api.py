from functools import lru_cache
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.agent import SwiggyCareAgent


app = FastAPI(
    title="Swiggy Care Copilot API",
    description="Refund risk, ticket classification and policy retrieval",
    version="1.0"
)


class TicketRequest(BaseModel):
    text: str = Field(min_length=1)


class PolicyRequest(BaseModel):
    question: str = Field(min_length=1)


class RefundRequest(BaseModel):
    order_id: str = Field(min_length=1)


class AgentRequest(BaseModel):
    message: str = Field(min_length=1)
    order_id: str | None = None


@lru_cache(maxsize=1)
def get_agent():
    return SwiggyCareAgent()


@app.get("/")
def home():
    return {
        "project": "Swiggy Care Copilot",
        "status": "running"
    }


@app.get("/health")
def health():
    try:
        get_agent()
        return {"status": "healthy"}
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Agent dependencies unavailable"
        )


@app.post("/classify")
def classify_ticket(request: TicketRequest):
    return get_agent().classify_ticket(request.text)


@app.post("/policy")
def retrieve_policy(request: PolicyRequest):
    return get_agent().retrieve_policy(request.question)


@app.post("/refund-risk")
def predict_refund(request: RefundRequest):
    try:
        result = get_agent().predict_refund(request.order_id)
    except (ValueError, KeyError):
        raise HTTPException(
            status_code=422,
            detail="Invalid order features"
        )

    if "error" in result:
        raise HTTPException(
            status_code=404,
            detail=result["error"]
        )

    return result


@app.post("/agent")
def agent_response(request: AgentRequest):
    return get_agent().respond(
        request.message,
        order_id=request.order_id
    )
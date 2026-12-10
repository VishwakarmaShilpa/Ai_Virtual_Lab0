from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from app.simulation.physics.ohm import ohms_law

app = FastAPI(title="AI Virtual Lab")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class OhmInput(BaseModel):
    voltage: float = Field(ge=0, le=24)
    resistance: float = Field(gt=0, le=1000)


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/experiments/ohms-law")
def run_ohms_law(data: OhmInput):
    return ohms_law(data.voltage, data.resistance)
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.audit import router as audit_router


app = FastAPI(
    title="MedAudit-Agent API",
    version="0.1.0",
    description="Multimodal medical invoice and insurance claim audit workflow powered by Xiaomi MiMo.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(audit_router, prefix="/api/v1")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "medaudit-agent"}

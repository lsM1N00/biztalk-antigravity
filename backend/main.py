from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from routers import convert

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

app = FastAPI(
    title="업무 말투 변환기 API",
    description="일상 문장을 수신 대상에 맞는 비즈니스 업무 말투로 변환하는 API",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 배포 시 실제 도메인으로 변경
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    """서버 상태를 확인한다."""
    return {"status": "ok"}


app.include_router(convert.router, prefix="/api")

if FRONTEND_DIR.exists():
    # API 라우트(/health, /api/*)와 /docs를 가리지 않도록 마지막에 마운트한다.
    app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")

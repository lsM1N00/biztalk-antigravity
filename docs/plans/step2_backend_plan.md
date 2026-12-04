# STEP 2. 백엔드 구현 계획

기준 문서: [PRD_업무말투변환기.md](../../PRD_업무말투변환기.md), [AGENTS.md](../../AGENTS.md)

---

## 1. 사전 조사 결과 (PRD 원칙 2: 조사 먼저, 구현 나중)

1. **Upstage Solar-Pro4 공식 모델 ID 확인 (Context7 `/websites/console_upstage_ai`)**
   - PRD §8 메모에는 `model="solar-Pro4"`로 표기되어 있으나, Upstage Console 공식 문서 기준 API 모델 식별자는 소문자 **`"solar-pro4"`** (`solar-pro4-260806`의 별칭)임.
   - 구현 시 모델명은 `"solar-pro4"`를 사용합니다.
2. **`ChatUpstage` 클래스 시그니처 확인 (`.venv` 설치 버전 `langchain-upstage==0.7.7`)**
   - `ChatUpstage(model="solar-pro4", ...)` 지원 확인.
   - 환경변수 `UPSTAGE_API_KEY`를 참조하므로, 루트 `.env`를 명시적 경로로 `load_dotenv()` 로드해야 `cd backend` 실행 환경에서도 안정적으로 키를 읽을 수 있음.
3. **FastAPI 정적 파일 및 라우팅 확인 (Context7 `/websites/fastapi_tiangolo`)**
   - `StaticFiles(directory=FRONTEND_DIR, html=True)`를 `/api` 및 `/health`, `/docs` 라우트 등록 **이후** 루트(`/`)에 마운트하면 API 및 Swagger UI와 충돌 없이 `frontend/index.html` 및 정적 자산(`/css/...`, `/js/...`) 서빙 가능.
   - 단, STEP 2 시점에는 `frontend/index.html`이 아직 없으므로(STEP 3에서 작성), 디렉토리가 존재하면 서버 기동은 정상 동작하며 `GET /` 요청은 STEP 3 구현 완료 후 200 응답을 반환함.

---

## 2. 구현 대상 파일 및 세부 설계

구현 순서는 PRD §8 STEP 2 순서를 따릅니다.

### Step 1. `backend/models/schemas.py` — Pydantic 요청/응답 모델
- `TargetAudience = Literal["boss", "colleague", "client", "team"]`
- `ConvertRequest(BaseModel)`:
  - `text: str = Field(..., min_length=1)` (공백만 입력 시에도 `field_validator`로 검증해 422 반환)
  - `target_audience: TargetAudience`
- `ConvertResponse(BaseModel)`:
  - `converted_text: str`
  - `target_audience: TargetAudience`
  - `original_text: str`

### Step 2. `backend/prompts/templates.py` — 수신 대상 4종 프롬프트 템플릿
- PRD §5 기준 `PROMPTS: dict[str, str]` 정의 (`boss`, `colleague`, `client`, `team`)
- 변환 결과만 깔끔하게 반환하도록 시스템 프롬프트에 원문 의미 보존 및 변환문 출력 지침 포함

### Step 3. `backend/services/tone_converter.py` — LangChain + Solar-Pro4 연동
- 프로젝트 루트 `.env` 로드 (`load_dotenv(Path(__file__).resolve().parents[2] / ".env")`)
- `ChatPromptTemplate.from_messages([("system", system_prompt), ("human", "{text}")])` + `ChatUpstage(model="solar-pro4")` 체인 구성 및 호출
- `convert_tone(text: str, target_audience: str) -> str` 함수 제공

### Step 4. `backend/routers/convert.py` — API 라우터
- `APIRouter()` 생성
- `POST /convert` (`main.py`에서 `prefix="/api"`와 결합해 `POST /api/convert` 노출)
- 정상 변환 시 `ConvertResponse` (200 OK) 반환
- LLM 호출 예외 발생 시 `HTTPException(status_code=500, detail="LLM API 호출 중 오류가 발생했습니다.")` 반환

### Step 5. `backend/main.py` — FastAPI 앱, CORS, Health Check, 정적 페이지 라우팅
- `FastAPI(title="업무 말투 변환기 API")` 앱 생성 (Swagger UI `/docs` 기본 제공)
- `CORSMiddleware` 설정 (`allow_origins=["*"]`, `allow_methods=["*"]`, `allow_headers=["*"]`)
- `GET /health` -> `{"status": "ok"}`
- `app.include_router(convert.router, prefix="/api")`
- `frontend/` 디렉토리 `StaticFiles(..., html=True)` 마운트 (`/` 경로)
- `backend/` 내 패키지 `__init__.py` 추가 및 `cd backend && uvicorn main:app --reload --port 8000` 기준으로 임포트 일관성 유지

---

## 3. 검증 계획 및 완료 기준 (Verification)

1. **로컬 서버 기동 확인**
   - `cd backend && ../.venv/bin/uvicorn main:app --port 8000` 정상 기동 확인
2. **엔드포인트 응답 검증**
   - `GET /health` → `200`, `{"status": "ok"}`
   - `GET /docs` → `200` (Swagger UI 페이지 로드)
   - `POST /api/convert` (유효 요청 4종 중 실제 호출 테스트: `UPSTAGE_API_KEY` 연동 확인) → `200`, `{ converted_text, target_audience, original_text }`
   - `POST /api/convert` (빈 `text` 또는 잘못된 `target_audience`) → `422`
3. **문서 최신화 (`AGENTS.md` §7)**
   - `PRD_업무말투변환기.md`: `2. 완료 체크리스트`의 백엔드 항목 및 `8. 단계별 구현 순서`의 `STEP 2. 백엔드 구현` 완료 체크 (`[x]`)
   - `AGENTS.md`: 현재 저장소 상태 최신화

---

## 4. 구현 제외 범위 (Out-of-Scope 확인)
- 로그인 / 회원 인증, 변환 이력 DB 저장, 과도한 재시도 로직 등은 구현하지 않습니다.

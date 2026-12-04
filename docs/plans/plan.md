# STEP 1. 환경 준비 구현 계획

기준 문서: [PRD_업무말투변환기.md](../../PRD_업무말투변환기.md), [AGENTS.md](../../AGENTS.md)

---

## 1. 사전 현황 점검 결과

1. **GitHub 레포지토리 (`1번`)**: 원격 저장소 `origin` (`lsM1N00/biztalk-antigravity.git`) 연결 및 `main` 브랜치 초기화 완료 상태
2. **Python 런타임**: `Python 3.12.11` 확인 (`.python-version` 기준 `3.12.11`, PRD 최소 요구 `3.11+` 충족)
3. **`.env` 파일 (`4번`)**: 프로젝트 루트에 `.env` 파일이 이미 존재함 (보안 지침에 따라 내용은 조회/수정하지 않음)
4. **미완료 항목**:
   - `backend/`, `frontend/` 하위 디렉토리 구조 미생성 (`2번`)
   - `.gitignore`에 `.env`만 포함되어 있음 (`3번`)
   - `backend/requirements.txt` 미작성 (`5번`)
   - `.venv/` 가상환경 생성 및 패키지 미설치 (`6번`)

---

## 2. 단계별 실행 계획

### Step 1. 디렉토리 구조 생성
PRD §6 명세에 따라 아래 디렉토리를 생성합니다.
- `backend/` (`routers/`, `services/`, `prompts/`, `models/`)
- `frontend/` (`css/`, `js/`)

### Step 2. `.gitignore` 보완
기존 `.env` 항목을 유지하고 PRD 부록 및 `AGENTS.md` §5 기준 무시 항목을 추가합니다.
- `.env`
- `.venv/`
- `__pycache__/`
- `*.pyc`
- `.DS_Store`
- `node_modules/`

### Step 3. `backend/requirements.txt` 작성 (Context7 & PyPI 최신 버전 확인 기준)
PRD 부록 패키지 목록과 Context7 / PyPI 조회 결과를 바탕으로 최신 버전을 명시합니다.
- `fastapi==0.165.0`
- `uvicorn==0.54.0`
- `langchain==1.5.2`
- `langchain-upstage==0.7.7`
- `python-dotenv==1.2.4`
- `pydantic==2.14.4`

### Step 4. 가상환경(`.venv`) 생성 및 의존성 설치
- 프로젝트 루트에 `python3 -m venv .venv` 실행
- `.venv/bin/pip install -r backend/requirements.txt` 실행
- 설치 검증: `.venv/bin/python -c "import fastapi, uvicorn, langchain, langchain_upstage, dotenv, pydantic; print('OK')"` 확인

### Step 5. 문서 최신화 (`AGENTS.md` §7 규칙)
- `PRD_업무말투변환기.md`:
  - `2. 완료 체크리스트`: `.env` 및 `.gitignore` 등록 항목 체크
  - `8. 단계별 구현 순서`: `### [x] STEP 1. 환경 준비` 완료 표시
- `AGENTS.md`: 현재 저장소 상태(`backend/`, `frontend/`, `.venv/`, `docs/plans/` 등) 및 계획 문서 작성 경로 규칙 최신화

---

## 3. 완료 기준 (Verification)

1. `backend/{routers,services,prompts,models}` 및 `frontend/{css,js}` 디렉토리 존재 확인
2. `.gitignore`에 `.env`, `.venv/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/` 포함 확인
3. `backend/requirements.txt` 작성 및 `.venv` 내 모든 패키지 import 성공 확인
4. `PRD_업무말투변환기.md` 및 `AGENTS.md` 상태 최신화 확인

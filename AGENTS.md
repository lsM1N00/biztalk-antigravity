# AGENTS.md — 업무 말투 변환기 (biztalk_antigravity)

이 파일은 `biztalk_antigravity` 프로젝트 루트에 적용되는 Antigravity 작업 규칙 및 프로젝트 안내서입니다.

---

## 1. 프로젝트 개요

- **프로젝트명**: 업무 말투 변환기 (One Day 바이브 코딩 프로젝트)
- **핵심 목적**: 사용자가 일상적인 문장으로 입력한 내용을 수신 대상(상사/임원, 타팀 동료, 고객/외부, 팀 내 동료)에 맞는 비즈니스 업무 말투로 자동 변환해 주는 웹 서비스
- **기준 문서**:
  - 프로그램 개요서: `개요서_업무말투변환기.md`
  - 제품 요구사항 명세서(실행 기준): `PRD_업무말투변환기.md`
- **현재 저장소 상태**:
  - STEP 1(환경 준비) 및 STEP 2(백엔드 구현: `backend/models/schemas.py`, `backend/prompts/templates.py`, `backend/services/tone_converter.py`, `backend/routers/convert.py`, `backend/main.py`)가 완료되어 로컬 서버 실행과 Solar-Pro4 연동 검증까지 마친 상태입니다. `frontend/`의 HTML/CSS/JS 소스 코드는 STEP 3에서 구현 예정입니다.
  - 루트의 `03_cu.jpg`는 개발 소스와 무관한 미추적(untracked) 이미지 파일이므로 수정·삭제·커밋하지 않습니다.

---

## 2. 기술 스택 및 아키텍처

- **런타임 / 가상환경**: Python `3.12.11` (`.python-version` 기준, PRD 최소 요구사항 `3.11+`), 프로젝트 루트 `.venv/` 사용 권장
- **백엔드**: FastAPI, Uvicorn, Pydantic, `python-dotenv`
- **AI 연동**: `langchain`, `langchain-upstage` (`ChatUpstage` + Upstage Solar-Pro4)
  - 참고: `개요서_업무말투변환기.md` 일부에 `Solar-Pro3` 표기가 있으나, `PRD_업무말투변환기.md`의 구현 기준은 **Solar-Pro4**입니다. 실제 모델 식별자(예: `solar-pro4` 등 대소문자/버전명)는 구현 전 반드시 공식 문서 또는 `context7` MCP로 확인하세요.
- **프론트엔드**: 프레임워크 없는 순수 HTML5 / CSS3 / ES6+ JavaScript
- **배포 대상**: GitHub + Vercel (`frontend/` 및 FastAPI 백엔드)

### 목표 디렉토리 구조 (PRD 기준)

```text
biztalk_antigravity/
├── .venv/                      # Python 가상환경 (Git 제외)
├── backend/
│   ├── main.py                 # FastAPI 앱, CORS, 정적 페이지 라우팅
│   ├── routers/
│   │   └── convert.py          # POST /api/convert 라우터
│   ├── services/
│   │   └── tone_converter.py   # LangChain + Upstage Solar 연동 로직
│   ├── prompts/
│   │   └── templates.py        # 수신 대상(4종)별 프롬프트 템플릿
│   ├── models/
│   │   └── schemas.py          # Pydantic 요청/응답 모델
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
├── .env                        # UPSTAGE_API_KEY 보관 (Git 제외)
├── .gitignore
├── .python-version
├── AGENTS.md
├── PRD_업무말투변환기.md
└── 개요서_업무말투변환기.md
```

---

## 3. 핵심 기능 및 API 명세 요약

### 구현 범위 (In-Scope)
- **백엔드**:
  - `GET /health` → `{"status": "ok"}`
  - `POST /api/convert` → 요청 `{ text, target_audience }`, 응답 `{ converted_text, target_audience, original_text }`
  - `target_audience` 허용 값 4종: `boss`(상사/임원), `colleague`(타팀 동료), `client`(고객/외부), `team`(팀 내 동료)
  - FastAPI 정적 페이지(`index.html`) 라우팅 및 Swagger UI(`/docs`) 제공
  - `.env`에서 `UPSTAGE_API_KEY` 로드 및 CORS 설정
- **프론트엔드**:
  - 원문 입력창, 수신 대상 4종 단일 선택 토글, `[변환하기]` 버튼, 로딩 상태 표시, 결과 출력창, `[복사하기]` 버튼

### 구현 제외 범위 (Out-of-Scope)
사용자가 명시적으로 요청하기 전까지 아래 기능은 임의로 추가하지 않습니다.
- 로그인 / 회원 인증 기능
- 변환 이력 저장 및 DB 구성
- 과도한 에러 재시도 로직 또는 PRD 범위를 벗어나는 부가 기능

---

## 4. Antigravity 개발 행동 규칙

### A. PRD 바이브 코딩 3원칙 준수
1. **완료 기준 우선**: 작업 전 PRD 체크리스트 범위 내에서 완료 조건을 명확히 하고, 요청되지 않은 기능을 임의로 덧붙이지 않습니다.
2. **조사 먼저, 구현 나중**: `langchain-upstage`, `fastapi` 등 외부 라이브러리·API 연동 코드를 작성하기 전에 패키지 최신 버전, 클래스 시그니처(`ChatUpstage`), 정확한 모델명을 `context7` MCP 또는 공식 문서로 먼저 확인한 뒤 구현합니다.
3. **버그 분석 먼저, 수정 나중**: 오류 발생 시 임의로 코드를 연쇄 수정하지 말고, 원인을 먼저 분석해 설명한 뒤 최소 범위로 수정합니다.

### B. 워크스페이스 스킬 활용
`.agents/skills/`에 등록된 프로젝트 스킬을 작업 성격에 맞게 따릅니다.
- **`karpathy-guidelines`**: 구현 전 가정과 선택지를 명확히 하고(Think Before Coding), 과도한 추상화 없이 단순하게 작성하며(Simplicity First), 요청과 직접 관련된 영역만 최소한으로 수정하고(Surgical Changes), 검증 가능한 완료 기준(서버 기동, 엔드포인트 응답 등)으로 결과를 확인합니다(Goal-Driven Execution).
- **`frontend-design`**: `frontend/` UI 제작·개선 시 템플릿 느낌을 피하고 간결하고 의도적인 시각 구조·가독성·접근성(모바일 대응, 키보드 포커스)을 반영하되, One Day 핵심 기능 우선 원칙과 균형을 맞춥니다.

### C. MCP 서버 활용 기준 (`.agents/mcp_config.json`)
- **`context7`**: `requirements.txt` 버전 명시 및 `langchain-upstage` / `fastapi` 최신 API 확인 시 우선 사용합니다.
- **`playwright`**: 프론트엔드 구현 후 실제 브라우저 렌더링·버튼 동작·콘솔 오류 검증 시 활용합니다.
- **`github`**: GitHub 저장소 연동 작업에 사용하되, 원격 푸시·브랜치 삭제 등 외부 반영 작업은 사용자 확인 후 진행합니다.

---

## 5. 보안, 환경 변수 및 Git 위생 규칙

- **`.env` 절대 보호**: `.env` 파일의 내용을 읽거나 출력하거나 수정·커밋하지 않습니다. 키 안내가 필요할 때는 `.env.example` 등 예시 형식(`UPSTAGE_API_KEY=your_api_key_here`)으로만 안내합니다.
- **`.gitignore` 보완**: 현재 `.gitignore`에는 `.env`만 등록되어 있습니다. 백엔드/프론트엔드 구현 단계에서 `.venv/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/`가 포함되도록 점검하세요.
- **배포 전 체크**:
  - 로컬 개발 시 `frontend/js/app.js`의 `API_BASE`는 로컬 서버(`http://localhost:8000` 또는 동일 오리진)를 바라보게 두고, 배포 시 실제 백엔드 URL/상대 경로와 CORS `allow_origins` 설정을 함께 점검합니다.
  - `03_cu.jpg` 등 프로젝트와 무관한 파일이 스테이징(`git add .`)에 포함되지 않도록 주의합니다.

---

## 6. 실행 및 검증 기준

코드 작성 또는 수정 후에는 가능한 범위에서 아래 항목을 실제로 검증하고 결과만 사실대로 보고합니다.
1. 백엔드 실행 확인: `cd backend && uvicorn main:app --reload --port 8000`
2. 헬스 체크 및 API 문서 확인: `GET /health`, `GET /docs`
3. 변환 엔드포인트 검증: `POST /api/convert` (유효 요청 200 및 잘못된 입력 422 확인)
4. 프론트엔드 동작 확인: 수신 대상 선택 토글, API 호출 및 로딩 상태, 결과 출력 및 클립보드 복사 동작

---


### 7. @PRD_업무말투변환기.md 문서와 AGENTS.md 문서 항상 최신화 하기
- 모든 변경사항이 발생하면 (예를 들어 기능이나 요구사항이 변경 되거나, 화면명세가 변경되거나, Source Code가 변경 되거나 라이브러리 버전이 변경되면) 관련된 markdown 문서들도 반드시 업데이트 합니다. 
- 구현이 완료된 사항들은 `@PRD_업무말투변환기.md\2. 완료 체크리스트`에 모두 체크표시를 해서 완료 되었음을 반드시 표시하세요.
- `@PRD_업무말투변환기.md\8. 단계별 구현 순서` 에서도 단계별로 구현이 완료되면 체크표시를 해서 완료 되었음을 반드시 표시하세요.
- 이후 작성하는 모든 계획(plan) 파일은 프로젝트 루트 하위 `docs/plans/` 디렉토리에 작성합니다.

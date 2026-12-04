# `POST /api/convert` Swagger UI 자동 테스트 결과 보고서

## 1. 테스트 개요

- **테스트 일시**: 2026-12-04 17:34 ~ 17:36 (KST)
- **테스트 대상**: `http://localhost:8000/docs` → `POST /api/convert` (`Convert Message`)
- **테스트 도구**: Playwright MCP (Headless Chromium)
- **공통 입력 원문 (`text`)**:
  > `오늘 요청하신 자료 아직 마무리 중이라 내일 오전까지 보내드려도 될까요?`

---

## 2. 테스트 결과 요약

| No. | `target_audience` | 수신 대상 | HTTP Status | Content-Length | 판정 |
| :-: | :--- | :--- | :---: | :---: | :---: |
| 1 | `boss` | 상사/임원 | `200` | `299` | PASS |
| 2 | `colleague` | 타팀 동료 | `200` | `580` | PASS |
| 3 | `client` | 고객/외부 | `200` | `392` | PASS |
| 4 | `team` | 팀 내 동료 | `200` | `279` | PASS |

- 전체 4종 `target_audience`(`boss`, `colleague`, `client`, `team`) 모두 정상적으로 `200 OK` 응답 및 `ConvertResponse` 스키마(`converted_text`, `target_audience`, `original_text`) 반환을 확인했습니다.

---

## 3. 수신 대상별 상세 테스트 결과

### 3-1. `boss` (상사/임원)

- **요청 Body**:
  ```json
  {
    "text": "오늘 요청하신 자료 아직 마무리 중이라 내일 오전까지 보내드려도 될까요?",
    "target_audience": "boss"
  }
  ```
- **응답 Status**: `200 OK`
- **응답 Body**:
  ```json
  {
    "converted_text": "오늘 요청해 주신 자료의 정리를 마무리하는 중이라, 내일 오전까지 발송해 드려도 될지 여쭙습니다.",
    "target_audience": "boss",
    "original_text": "오늘 요청하신 자료 아직 마무리 중이라 내일 오전까지 보내드려도 될까요?"
  }
  ```
- **어조 관찰**: 격식 있는 경어체(`여쭙습니다`, `발송해 드려도`)로 간결하고 공손하게 변환됨.
- **스크린샷**: `./post_convert_boss-2026-12-04T08-35-27-634Z.png`

---

### 3-2. `colleague` (타팀 동료)

- **요청 Body**:
  ```json
  {
    "text": "오늘 요청하신 자료 아직 마무리 중이라 내일 오전까지 보내드려도 될까요?",
    "target_audience": "colleague"
  }
  ```
- **응답 Status**: `200 OK`
- **응답 Body**:
  ```json
  {
    "converted_text": "안녕하세요. 오늘 요청해 주신 자료는 현재 마무리 작업 중이어서 내일 오전까지 보내드려도 괜찮을지 문의드립니다. 부득이하게 일정 조정이 필요한 점 양해 부탁드리며, 필요하신 시점에 맞춰 최대한 신속하게 전달드리겠습니다. 추가 사항이나 조정이 필요하시면 언제든 편하게 말씀해 주세요. 감사합니다.",
    "target_audience": "colleague",
    "original_text": "오늘 요청하신 자료 아직 마무리 중이라 내일 오전까지 보내드려도 될까요?"
  }
  ```
- **어조 관찰**: 인사말과 양해·협조 요청이 포함된 정중하고 협조적인 비즈니스 어조로 변환됨.
- **스크린샷**: `./post_convert_colleague-2026-12-04T08-35-57-982Z.png`

---

### 3-3. `client` (고객/외부)

- **요청 Body**:
  ```json
  {
    "text": "오늘 요청하신 자료 아직 마무리 중이라 내일 오전까지 보내드려도 될까요?",
    "target_audience": "client"
  }
  ```
- **응답 Status**: `200 OK`
- **응답 Body**:
  ```json
  {
    "converted_text": "오늘 요청해 주신 자료는 현재 마무리 작업 중이며, 보다 꼼꼼하게 정리하여 내일 오전 중으로 보내드리겠습니다. 기다려 주셔서 감사드리며, 진행에 참고 부탁드립니다.",
    "target_audience": "client",
    "original_text": "오늘 요청하신 자료 아직 마무리 중이라 내일 오전까지 보내드려도 될까요?"
  }
  ```
- **어조 관찰**: 감사 표현과 신뢰감을 주는 정중한 서비스 어조(`꼼꼼하게 정리하여`, `기다려 주셔서 감사드리며`)로 변환됨.
- **스크린샷**: `./post_convert_client-2026-12-04T08-36-24-401Z.png`

---

### 3-4. `team` (팀 내 동료)

- **요청 Body**:
  ```json
  {
    "text": "오늘 요청하신 자료 아직 마무리 중이라 내일 오전까지 보내드려도 될까요?",
    "target_audience": "team"
  }
  ```
- **응답 Status**: `200 OK`
- **응답 Body**:
  ```json
  {
    "converted_text": "오늘 요청하신 자료는 현재 마무리 작업 중이라, 내일 오전까지 전달해도 괜찮을까요?",
    "target_audience": "team",
    "original_text": "오늘 요청하신 자료 아직 마무리 중이라 내일 오전까지 보내드려도 될까요?"
  }
  ```
- **어조 관찰**: 불필요한 미사여구 없이 간결하고 실무적인 어조로 변환됨.
- **스크린샷**: `./post_convert_team-2026-12-04T08-36-45-288Z.png`

---

## 4. 종합 결론

- `POST /api/convert` 엔드포인트는 Swagger UI를 통한 4종 `target_audience` 요청 모두에서 오류 없이 `200 OK` 응답을 반환했습니다.
- 각 수신 대상별 프롬프트([templates.py](../../backend/prompts/templates.py)) 의도에 맞게 경어체·협조·서비스·실무 어조의 차이가 명확히 반영되었습니다.

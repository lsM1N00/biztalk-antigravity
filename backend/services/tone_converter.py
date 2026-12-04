import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_upstage import ChatUpstage

from prompts.templates import PROMPTS

_ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=_ENV_PATH)

UPSTAGE_MODEL = "solar-pro4"


def _get_llm() -> ChatUpstage:
    """UPSTAGE_API_KEY를 확인한 뒤 Solar-Pro4 채팅 모델을 생성한다."""
    if not os.getenv("UPSTAGE_API_KEY"):
        raise RuntimeError("UPSTAGE_API_KEY 환경 변수가 설정되지 않았습니다.")
    return ChatUpstage(model=UPSTAGE_MODEL)


def convert_tone(text: str, target_audience: str) -> str:
    """원문을 수신 대상에 맞는 업무 말투로 변환한다."""
    system_prompt = PROMPTS.get(target_audience)
    if system_prompt is None:
        raise ValueError(f"지원하지 않는 수신 대상입니다: {target_audience}")

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "{system_prompt}"),
            ("human", "{text}"),
        ]
    )
    chain = prompt | _get_llm()
    response = chain.invoke({"system_prompt": system_prompt, "text": text})
    content = response.content if isinstance(response.content, str) else str(response.content)
    return content.strip()

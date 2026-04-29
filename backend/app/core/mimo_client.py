from dataclasses import dataclass


@dataclass(frozen=True)
class MiMoModelProfile:
    reasoning_model: str = "mimo-v2.5-reasoning"
    multimodal_model: str = "mimo-v2.5-vision"
    report_model: str = "mimo-v2.5"


class MiMoClient:
    """Thin boundary for MiMo API calls.

    The prototype defaults to deterministic local behavior so the project can be
    reviewed without credentials. Production code should implement the actual
    HTTPS call here and keep downstream Agent interfaces unchanged.
    """

    def __init__(self, profile: MiMoModelProfile | None = None) -> None:
        self.profile = profile or MiMoModelProfile()

    def complete_json(self, system_prompt: str, user_prompt: str) -> dict:
        return {
            "mode": "mock",
            "model": self.profile.reasoning_model,
            "system_prompt_preview": system_prompt[:120],
            "user_prompt_preview": user_prompt[:120],
        }

    def complete_text(self, system_prompt: str, user_prompt: str) -> str:
        return (
            "该报告由 MedAudit-Agent 原型生成。生产环境中这里会调用 "
            f"{self.profile.report_model} 生成面向审核人员的可解释报告。"
        )

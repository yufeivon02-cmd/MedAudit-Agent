import re

from app.agents.base import Agent
from app.domain.schemas import Evidence, OcrSource


class OcrCleanerAgent(Agent[list[OcrSource], tuple[str, list[Evidence], list[str]]]):
    name = "ocr-cleaner"

    def run(self, payload: list[OcrSource]) -> tuple[str, list[Evidence], list[str]]:
        merged = []
        evidence: list[Evidence] = []
        warnings: list[str] = []

        for source in payload:
            text = source.text.strip()
            normalized = self._normalize_money_separators(text)
            if normalized != text:
                warnings.append(f"{source.provider}: detected suspicious money separator pattern")
                evidence.append(
                    Evidence(
                        source=source.provider,
                        field_path="ocr_text",
                        raw_value=text[:160],
                        normalized_value=normalized[:160],
                        confidence=source.confidence,
                    )
                )
            merged.append(f"[{source.provider}]\n{normalized}")

        return "\n\n".join(merged), evidence, warnings

    @staticmethod
    def _normalize_money_separators(text: str) -> str:
        pattern = re.compile(r"(?P<head>\d{1,3})\.(?P<thousand>\d{3})\.(?P<cent>\d{2})")
        return pattern.sub(r"\g<head>,\g<thousand>.\g<cent>", text)

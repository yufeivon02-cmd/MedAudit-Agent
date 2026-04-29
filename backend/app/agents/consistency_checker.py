from app.agents.base import Agent
from app.domain.schemas import ConsistencyFinding, OcrSource, RiskLevel, StructuredClaim


class ConsistencyCheckerAgent(Agent[tuple[StructuredClaim, list[OcrSource]], list[ConsistencyFinding]]):
    name = "consistency-checker"

    def run(self, payload: tuple[StructuredClaim, list[OcrSource]]) -> list[ConsistencyFinding]:
        claim, sources = payload
        findings: list[ConsistencyFinding] = []

        if len(sources) >= 2:
            left, right = sources[0], sources[1]
            findings.append(
                ConsistencyFinding(
                    field="OCR 来源覆盖",
                    left=left.provider,
                    right=right.provider,
                    verdict="可交叉验证",
                    reason="存在至少两个 OCR/视觉结果，可进行字段级和金额级交叉验证。",
                )
            )

        if claim.total_amount and claim.items:
            item_sum = round(sum(item.amount.value for item in claim.items), 2)
            total = round(claim.total_amount.value, 2)
            if abs(item_sum - total) <= 0.01:
                findings.append(
                    ConsistencyFinding(
                        field="明细合计",
                        left=str(item_sum),
                        right=str(total),
                        verdict="一致",
                        reason="费用明细合计等于票据总金额。",
                    )
                )
            else:
                findings.append(
                    ConsistencyFinding(
                        field="明细合计",
                        left=str(item_sum),
                        right=str(total),
                        verdict="不一致",
                        reason=f"费用明细合计与票据总金额差异 {round(total - item_sum, 2)} 元。",
                        risk_level=RiskLevel.HIGH,
                    )
                )

        return findings

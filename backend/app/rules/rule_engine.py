from app.domain.schemas import AuditIssue, Evidence, RiskLevel, StructuredClaim


class RuleEngine:
    def evaluate(self, claim: StructuredClaim) -> list[AuditIssue]:
        issues: list[AuditIssue] = []
        issues.extend(self._required_fields(claim))
        issues.extend(self._amount_balance(claim))
        issues.extend(self._duplicate_items(claim))
        return issues

    def _required_fields(self, claim: StructuredClaim) -> list[AuditIssue]:
        required = {
            "hospital_name": "医院名称缺失",
            "invoice_no": "票据号码缺失",
            "visit_date": "就诊日期缺失",
            "total_amount": "总金额缺失",
        }
        issues = []
        for field, title in required.items():
            if getattr(claim, field) is None:
                issues.append(
                    AuditIssue(
                        issue_id=f"missing_{field}",
                        rule_id="required_field_check",
                        title=title,
                        description=f"关键字段 {field} 未从材料中稳定抽取，可能影响理赔审核。",
                        risk_level=RiskLevel.MEDIUM,
                        suggestion="建议人工复核原始票据，并补录缺失字段。",
                    )
                )
        return issues

    def _amount_balance(self, claim: StructuredClaim) -> list[AuditIssue]:
        if not (claim.total_amount and claim.items):
            return []
        item_sum = round(sum(item.amount.value for item in claim.items), 2)
        total = round(claim.total_amount.value, 2)
        if abs(item_sum - total) <= 0.01:
            return []
        return [
            AuditIssue(
                issue_id="amount_sum_mismatch",
                rule_id="amount_sum_check",
                title="费用明细合计与总金额不一致",
                description=f"明细合计 {item_sum} 元，票据总金额 {total} 元。",
                risk_level=RiskLevel.HIGH,
                evidence=[
                    Evidence(source="rule_engine", field_path="items.sum", raw_value=str(item_sum)),
                    Evidence(source="rule_engine", field_path="total_amount", raw_value=str(total)),
                ],
                suggestion="建议人工核对费用清单、票据总金额和是否存在漏识别项目。",
            )
        ]

    def _duplicate_items(self, claim: StructuredClaim) -> list[AuditIssue]:
        seen: dict[tuple[str, float], int] = {}
        for item in claim.items:
            key = (item.name, item.amount.value)
            seen[key] = seen.get(key, 0) + 1
        return [
            AuditIssue(
                issue_id=f"duplicate_item_{index}",
                rule_id="duplicate_charge_check",
                title="疑似重复收费项目",
                description=f"项目 {name} 以相同金额 {amount} 元出现 {count} 次。",
                risk_level=RiskLevel.MEDIUM,
                suggestion="建议结合处方、检查报告和收费明细确认是否为合理重复。",
            )
            for index, ((name, amount), count) in enumerate(seen.items(), start=1)
            if count > 1
        ]

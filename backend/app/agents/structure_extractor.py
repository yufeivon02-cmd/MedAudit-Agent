import re

from app.agents.base import Agent
from app.domain.schemas import DocumentType, Evidence, LineItem, MoneyAmount, StructuredClaim


class StructureExtractorAgent(Agent[tuple[str, list[Evidence], list[str], DocumentType], StructuredClaim]):
    name = "structure-extractor"

    def run(self, payload: tuple[str, list[Evidence], list[str], DocumentType]) -> StructuredClaim:
        text, inherited_evidence, warnings, document_type = payload
        total = self._find_amount(text, ["合计", "总金额", "金额合计", "费用总额"])
        self_paid = self._find_amount(text, ["个人支付", "个人自付", "个人负担", "个人总负担"])
        insurance_paid = self._find_amount(text, ["医保支付", "统筹支付", "基金支付"])

        items = self._extract_items(text)
        return StructuredClaim(
            document_type=document_type,
            hospital_name=self._find_after(text, ["医院", "医疗机构名称"]),
            patient_name_masked=self._mask_name(self._find_after(text, ["姓名", "患者"])),
            invoice_no=self._find_after(text, ["发票号", "票据号码", "电子票据代码"]),
            visit_date=self._find_date(text),
            department=self._find_after(text, ["科室", "就诊科室"]),
            total_amount=MoneyAmount(value=total) if total is not None else None,
            self_paid=MoneyAmount(value=self_paid) if self_paid is not None else None,
            insurance_paid=MoneyAmount(value=insurance_paid) if insurance_paid is not None else None,
            items=items,
            evidence=inherited_evidence,
            warnings=warnings,
        )

    @staticmethod
    def _find_amount(text: str, labels: list[str]) -> float | None:
        for label in labels:
            match = re.search(label + r"[:：\s]*([0-9,]+(?:\.[0-9]{1,2})?)", text)
            if match:
                return float(match.group(1).replace(",", ""))
        return None

    @staticmethod
    def _find_after(text: str, labels: list[str]) -> str | None:
        for label in labels:
            match = re.search(label + r"[:：\s]*([^\n\r，,;；]{2,40})", text)
            if match:
                return match.group(1).strip()
        return None

    @staticmethod
    def _find_date(text: str) -> str | None:
        match = re.search(r"(20\d{2})[-年/.](\d{1,2})[-月/.](\d{1,2})", text)
        if not match:
            return None
        year, month, day = match.groups()
        return f"{year}-{int(month):02d}-{int(day):02d}"

    @staticmethod
    def _mask_name(name: str | None) -> str | None:
        if not name:
            return None
        if len(name) <= 1:
            return "*"
        return name[0] + "*" * (len(name) - 1)

    @staticmethod
    def _extract_items(text: str) -> list[LineItem]:
        items: list[LineItem] = []
        for line in text.splitlines():
            match = re.search(r"(?P<name>[\u4e00-\u9fa5A-Za-z\-（）()]{2,30})\s+(?P<amount>\d+(?:\.\d{1,2})?)", line)
            if not match:
                continue
            name = match.group("name").strip()
            if any(skip in name for skip in ["合计", "总金额", "个人支付", "医保支付"]):
                continue
            category = "检查费" if any(word in name for word in ["检查", "测定", "眼压"]) else "未分类"
            items.append(LineItem(name=name, category=category, amount=MoneyAmount(value=float(match.group("amount")))))
        return items[:50]

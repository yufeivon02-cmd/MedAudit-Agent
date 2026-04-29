# Agent 工作流设计

## 六 Agent 协作

1. **OCR-Cleaner Agent**
   - 输入：OCR A、OCR B、MiMo Vision 结果。
   - 输出：清洗文本、疑似 OCR 错误、字段证据。
   - MiMo 价值：识别格式不同但语义等价的金额和字段别名。

2. **Structure-Extractor Agent**
   - 输入：清洗文本和文档类型。
   - 输出：统一 `StructuredClaim` JSON。
   - MiMo 价值：处理不同医院、不同票据版式的字段差异。

3. **Consistency-Checker Agent**
   - 输入：结构化结果和多源 OCR。
   - 输出：一致、语义一致、格式等价、不一致、缺失、需复核。
   - MiMo 价值：判断“检查费 236”与“多个明细合计 236”的语义一致性。

4. **Rule-Audit Agent**
   - 输入：结构化 Claim。
   - 输出：规则命中的异常项。
   - MiMo 价值：结合规则结果判断哪些异常影响审核结论。

5. **Evidence-Trace Agent**
   - 输入：异常项和一致性结论。
   - 输出：证据链、风险解释、人工复核标记。
   - MiMo 价值：把分散证据组织为可读推理链。

6. **Report-Writer Agent**
   - 输入：结构化字段、规则结果、证据链。
   - 输出：Markdown/PDF 审核报告。
   - MiMo 价值：生成面向审核员、申请人和技术评审的多版本报告。

## 防幻觉策略

- 字段必须附带来源和证据。
- 规则结论优先于模型自由推断。
- 报告只能引用已抽取字段、规则结果和证据链。
- 低置信度字段进入人工复核队列。
- 每个 Agent 输出均可单独记录和回放。

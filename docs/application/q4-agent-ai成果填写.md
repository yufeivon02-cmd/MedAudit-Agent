# Q4 Agent / AI 驱动成果填写稿

_用于 Xiaomi MiMo Orbit 申请表第 04 题，可直接复制“推荐填写版”到表单。_

---

## 📋 推荐填写版

我正在构建 MedAudit-Agent：一个基于 Xiaomi MiMo 的多模态医疗票据与保险理赔智能审核 Agent。它解决的核心痛点是：医疗发票、费用明细、医保结算单、处方和病历摘要格式复杂，人工审核需要逐项核对字段、金额和材料一致性，成本高且容易漏判；普通 OCR 只能识别文字，不能判断金额是否矛盾、费用大类与明细是否语义一致、哪些异常需要人工复核。

系统核心流程是多 Agent 协作：OCR-Cleaner Agent 清洗多 OCR/视觉模型结果，修正 `2.394.01` 这类金额格式错误；Structure-Extractor Agent 将票据转成统一 JSON；Consistency-Checker Agent 比较百度 OCR、PaddleOCR、MiMo Vision 等结果，区分“格式不同但语义一致”和“实质不一致”；Rule-Audit Agent 执行金额合计、字段完整性、重复收费、理赔材料缺失等规则；Evidence-Trace Agent 为每个异常生成证据链；Report-Writer Agent 输出审核摘要、风险等级和人工复核建议。

我已在本地实现项目作品包，包括 FastAPI 后端骨架、六个 Agent 编排、规则引擎、统一数据契约、脱敏样例、前端审核控制台原型、企业级架构文档和 Demo 讲解脚本。该项目将 MiMo 用在长上下文材料理解、多轮推理、结构化抽取、语义对比和可解释报告生成中。单个理赔案件可能包含多页材料和多份 OCR 结果，预计单案消耗约 18k-120k Token；后续批量评估字段抽取准确率、异常召回率和漏判率，也需要持续大量 Token 支持。

## 📋 精简填写版

我正在构建 MedAudit-Agent：基于 Xiaomi MiMo 的多模态医疗票据与保险理赔智能审核 Agent。它解决医疗发票、费用明细、医保结算单、处方和病历摘要人工审核成本高、OCR 结果不稳定、金额异常容易漏判的问题。

系统采用多 Agent 流程：OCR-Cleaner 清洗多 OCR/视觉模型结果；Structure-Extractor 抽取统一 JSON；Consistency-Checker 判断字段、金额和费用明细是否一致；Rule-Audit 执行金额合计、字段完整性、重复收费和理赔材料缺失规则；Evidence-Trace 生成证据链；Report-Writer 输出风险等级、异常说明和人工复核建议。

我已实现 FastAPI 后端骨架、六个 Agent 编排、规则引擎、数据契约、脱敏样例、前端审核控制台和申请展示文档。该项目能充分体现 MiMo 在长上下文理解、多轮推理、结构化输出和行业审核场景中的价值。单个理赔案件可能包含多页材料和多 OCR 结果，预计单案消耗 18k-120k Token，后续批量评估和 Prompt 优化也需要持续较高 Token 额度。

## 📋 可替换量化信息

| 字段 | 建议填写 |
| --- | --- |
| 项目名称 | MedAudit-Agent |
| 当前成果 | 后端骨架、Agent 编排、规则引擎、前端原型、架构文档、样例数据 |
| Agent 数量 | 6 个 |
| 单案 Token 预估 | 18k-120k |
| 评估指标 | 字段抽取准确率、金额一致性检测准确率、异常召回率、漏判率 |
| 计划产出 | Web Demo、技术文章、演示视频、脱敏样例集、评估报告 |

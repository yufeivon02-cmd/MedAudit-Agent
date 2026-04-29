# MedAudit-Agent

MedAudit-Agent 是一个基于 Xiaomi MiMo 的多模态医疗票据与保险理赔智能审核系统原型。它不是单点 OCR Demo，而是一个面向严肃审核场景的企业级 Agent 工作流：多源 OCR 清洗、结构化抽取、金额与字段一致性校验、规则审计、证据链生成和可解释审核报告。

## 平台截图

![MedAudit-Agent 审核控制台](docs/assets/screenshots/01-audit-dashboard.png)

![多 OCR 结果对比界面](docs/assets/screenshots/02-ocr-comparison.png)

![多 Agent 审核流程界面](docs/assets/screenshots/03-agent-workflow.png)

![证据链与审核报告界面](docs/assets/screenshots/04-evidence-report.png)

![风险复核工作台界面](docs/assets/screenshots/05-risk-review.png)

本仓库用于申请 Xiaomi MiMo Orbit Token 创造者激励计划，重点展示：

- MiMo 长上下文处理：一次理赔材料可包含发票、费用明细、医保结算单、处方和病历摘要。
- MiMo 多轮推理：每个审核任务拆成 Cleaner、Extractor、Checker、Auditor、Evidence、Reporter 六个 Agent。
- MiMo 工具调用价值：模型输出不直接作为结论，而是与规则引擎、证据链和人工复核闭环协同。
- 行业落地价值：降低医疗/保险审核人工成本，重点优化漏判率和可解释性。

## 目录结构

```text
backend/                 FastAPI 后端与 Agent 编排骨架
frontend/                评审展示用 Web Demo 前端原型
docs/architecture/       企业架构、流程和数据契约说明
docs/api/                API 契约摘要
docs/application/        Token 申请材料、项目说明和高额度论证
docs/demo/               Demo 脚本、评审展示说明
samples/cases/           脱敏样例输入输出
config/                  规则、模型和环境配置样例
docker-compose.yml       前后端容器化部署示意
MedAudit-Agent项目规划.md  原始项目规划
```

## 完整度说明

当前项目已经包含前端和后端：

- **前端**：审核控制台原型，展示材料输入、多 OCR 对比、Agent 流程、风险结论和证据链摘要。
- **后端**：FastAPI API、六 Agent 编排、规则引擎、MiMo 调用边界、案件仓储边界、审计事件边界和统一数据契约。
- **文档**：企业架构、Agent 流程、数据契约、API 摘要、安全合规、路线图、Demo 脚本和申请表填写稿。
- **部署**：提供 `Dockerfile` 和 `docker-compose.yml`，体现前后端分离和后续企业部署方式。

这是一个面向评审和申请展示的企业级作品骨架，不承诺当前版本接入真实 MiMo Key 或完整生产运行。

## 快速预览

后端当前是可扩展骨架，不要求真实调用 MiMo 即可展示完整审核链路：

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -e .
uvicorn app.main:app --reload --port 8000
```

前端原型可用任意静态服务器打开：

```bash
cd frontend
python -m http.server 5173
```

浏览器访问 `http://localhost:5173`，即可看到面向评审的审核控制台。

## 核心工作流

1. Intake：接收票据、费用清单、OCR 文本或多模型识别结果。
2. OCR Cleaner Agent：清洗金额格式、字段别名、OCR 常见错误。
3. Structure Extractor Agent：抽取统一 JSON，并保留字段证据。
4. Consistency Checker Agent：比较多 OCR 结果、发票与明细、总额与分项。
5. Rule Audit Agent：执行确定性规则，输出风险项。
6. Evidence Trace Agent：把每个异常绑定到来源字段、规则和置信度。
7. Report Writer Agent：生成可导出的审核报告和人工复核建议。

## 评审亮点

- **复杂任务链路**：单次理赔审核天然消耗长上下文和多轮 Token，适合高额度 Token 申请。
- **可解释而非黑盒**：所有结论都有规则 ID、证据路径和原始 OCR 片段。
- **规则 + Agent 双轨**：金额、字段完整性等关键逻辑用规则兜底，大模型负责语义归一、证据组织和报告生成。
- **可扩展产品形态**：从 Web Demo 可扩展到批量审核、队列、审计日志、评估报表和人工反馈闭环。

## 关键文档

- [企业级架构说明](docs/architecture/enterprise-architecture.md)
- [Agent 工作流设计](docs/architecture/agent-workflow.md)
- [数据契约与审计对象](docs/architecture/data-contract.md)
- [安全与合规设计](docs/architecture/security-compliance.md)
- [API 摘要](docs/api/openapi-summary.md)
- [MiMo Token 高额度申请材料](docs/application/mimo-token-application.md)
- [Q4 表单填写稿](docs/application/q4-agent-ai成果填写.md)
- [Demo 展示脚本](docs/demo/demo-script.md)
- [项目路线图](docs/roadmap.md)

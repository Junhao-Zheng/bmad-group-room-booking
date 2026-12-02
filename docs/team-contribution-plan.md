# 三人小组分工与项目验证

小组成员为 **郑俊豪（2601020043）**、**刘茜雅（2601020041）**、**黄欣（2601020037）**。下表列出全项目各交付模块的主负责人、配合人、交付归口与项目验证结果。仓库中历史 Git 提交由组长开发环境集中整理，详见 [AI 使用与贡献说明](ai-use-and-contributions.md) 的如实披露。

## 1. 模块责任分工

| 项目内容 | 主负责人 | 配合人 | 负责职责 |
|---|---|---|---|
| 选题、真实问题、目标用户、范围和成功度量（`product-brief.md`） | 郑俊豪 | 黄欣 | 梳理课题组真实场景与假设，说明选题与并发痛点依据 |
| 编号需求、验收标准、NFR 和范围外（`PRD.md`） | 郑俊豪 | 刘茜雅 | 逐项核对业务规则与软件行为，说明 7 天、审批、8 周周期、任意分钟等决定 |
| 架构、8 项 ADR 及被否决备选方案（`architecture.md`） | 刘茜雅 | 郑俊豪 | 核对技术取舍、并发互斥、权限边界和故障回滚，负责架构答辩解释 |
| 技术版本与 16 条实现规则（`project-context.md`） | 刘茜雅 | 黄欣 | 核对 16 条规则与当前 schema v7 代码一致 |
| 史诗、故事与可测试验收（`epics.md` 与故事卡） | 黄欣 | 郑俊豪 | 核对 3+1 史诗、12+5 故事及验收标准与需求双向对应 |
| 两轮冲刺、状态流转与过程追踪（`sprint-status.yaml`） | 黄欣 | 刘茜雅 | 核对版本化提交、重开返工与压缩增量边界说明 |
| 源码、本地启动与功能测试 | 刘茜雅 | 郑俊豪 | 按 README 复现安装启动，核对主要业务路径与自动化回归 |
| 并发、安全、性能、持久化 NFR 证据 | 刘茜雅 | 黄欣 | 核对 NFR-01—04 复跑命令、原始样本与适用边界 |
| 人机决策日志（25 条记录 / 8 次实质修改，`decision-log.md`） | 郑俊豪 | 刘茜雅、黄欣 | 核对真实人工意见、需求依据、代码落点与事后验证 |
| 实验 A 对照、统一评审与局限分析 | 黄欣 | 刘茜雅 | 核对 X/Y 同基线冻结结果、五项指标与负结果局限 |
| 复盘报告与自定义 `bmb` 工作流（`retrospective.md`、`bmb-custom-workflow.md`） | 黄欣 | 郑俊豪 | 阐释规划深度、净收益反转条件、规则拦截实证及 `bmad-doc-sync-audit` 效果 |
| 运行说明、AI 声明与仓库交付（`README.md`） | 郑俊豪、刘茜雅 | 黄欣 | 核对评审机启动体验、工具模型披露与公开仓库完整性 |
| 演示录屏与章节材料（`demo/room-booking-demo.mp4`） | 黄欣 | 郑俊豪 | 整理与提交演示视频，兼顾取舍决策、架构追踪、实操与实验复盘 |
| 课堂里程碑（M1–M4）与实验 B 说明 | 郑俊豪统筹；刘茜雅负责技术部分 | 黄欣 | 课堂里程碑按真实发生记录；实验 B 按课程安排免做 |

## 2. 交付汇总

| 负责人 | 归口模块 | 当前交付状态 | 主要入口 |
|---|---|---|---|
| 郑俊豪（2601020043） | 需求基线、人机决策、网站试用反馈与交付统筹 | 25 条决策（8 次实质修改）与 9 项网站试用反馈全部落地并闭环验证 | [decision-log.md](../decision-log.md)、[feedback-2026-11-17.md](evidence/feedback-2026-11-17.md) |
| 刘茜雅（2601020041） | 架构 ADR、v7 实现规则、运行说明与 NFR 质量验证 | 8 项 ADR、16 条 v7 规则、264 Python / 415 JS 全量测试及 Chrome 双视口/重启/性能验证通过 | [architecture.md](../_bmad-output/planning-artifacts/architecture.md)、[traceability.md](traceability.md)、[verification.md](verification.md) |
| 黄欣（2601020037） | 史诗故事、两次冲刺、实验 A、复盘、`bmb` 扩展与演示录屏 | 12+5 故事、两轮冲刺、实验 A 负结果、完整五指标与文献对照复盘、`bmad-doc-sync-audit` 及平衡版演示录屏均已收口 | [epics.md](../_bmad-output/planning-artifacts/epics.md)、[experiment-a-results.md](experiment-a-results.md)、[retrospective.md](../retrospective.md)、[bmb-custom-workflow.md](bmb-custom-workflow.md)、[demonstration-plan.md](demonstration-plan.md) |

## 3. 人工业务复核与试用记录

| 日期 | 成员 | 对象与操作 | 发现与决定 | 依据 |
|---|---|---|---|---|
| 2026-11-13 至 2026-11-15 | 郑俊豪 | 结合课题组真实组会安排逐项审查需求与审批规则 | 推翻单组范围、直订、30 天窗、直取消、逐条维护与无周期限制，确立大组共享、本人导师审批/取消确认、7 天首场 + 8 周整批周期与批量维修停用 | [D-005 至 D-023](../decision-log.md) |
| 2026-11-17 | 郑俊豪 | 实测预约网页并提交含截图的 9 项 Word 问题清单 | 指出凌晨 05:30/1 人可约、分钟限 00/30、列表缺筛选与待审不易定位等问题；确认每日 08:00—22:00、至少 3 人与任意整分钟规则并升级 schema v7 | [feedback-2026-11-17.md](evidence/feedback-2026-11-17.md) |

## 4. 项目验证记录

| 日期 | 核对内容 | 结果 | 依据 |
|---|---|---|---|
| 2026-11-17 | 核对 9 项网站反馈处理、v6→v7 升级、重启持久化与 v7 查询性能 | 9 项全部落地；262 Python / 415 JS 通过；双视口 10:10—11:10 流程通过；v7 NFR-03 200 样本 P95 = 19.772 ms、0 错误 | [feedback-2026-11-17.md](evidence/feedback-2026-11-17.md)、[verification.md](verification.md) |
| 2026-11-24 | 复跑迁移、导师审批、取消、周期预约与批量停用定向测试 | 36 项核心定向测试全部通过 | [test_minute_migration.py](../tests/test_minute_migration.py)、[test_supervised_booking.py](../tests/test_supervised_booking.py)、[test_batch_maintenance.py](../tests/test_batch_maintenance.py) |
| 2026-12-02 | 执行 `bmb` 自定义同步审计（Before → After）、全量回归测试与平衡版演示录屏 | 同步审计从 45 项错误收口至 0 错误 PASS；264 Python / 415 JS 全通过；演示录屏兼顾决策取舍、追溯链、实操与实验复盘 | [after-sync.json](evidence/bmb-doc-sync-audit/after-sync.json)、[demonstration-plan.md](demonstration-plan.md) |

# 增量迭代与冲刺执行计划

本项目采用“**两轮核心基线冲刺 + 人工业务复核增量（Epic 4） + 真实试用反馈迭代（v7）**”的渐进式交付路线。两轮基线冲刺在同日内按真实顺序压缩执行，所有 Git 提交保留真实时间戳，不倒填四周日历，也不虚构未召开的线下站会或课堂临时变更。团队成员分工见 [三人分工与项目验证](team-contribution-plan.md)。

| 增量阶段 | 核心目标 | 覆盖故事 / 变更 | 完成证据 |
|---|---|---|---|
| **Sprint 1**（基线增量 1） | 成员能安全登录、查询可用房间、提交预约、安全重放、查看历史并取消 | 1.1、1.2、1.3、2.1、2.2、2.3、2.4 | [sprint-1-review.md](sprints/sprint-1-review.md)、标签 `sprint-1` |
| **Sprint 2**（基线增量 2 + 实验 A） | 管理员维护房间与停用、执行实验 A 隔离对照（X=2.5 / Y=3.3）、审计与真实重启 | 3.1、3.2、2.5（X）、3.3（Y）、3.4 | [sprint-2-review.md](sprints/sprint-2-review.md)、[实验 A 结果](experiment-a-results.md)、标签 `sprint-2` |
| **Epic 4**（人工复核变更增量） | 落实 11-13 至 11-15 逐项复核确定的大组共享、导师审批、取消确认、8 周整批周期与批量维修停用 | 4.1、4.2、4.3、4.4、4.5（D-005 至 D-023） | [verification.md](verification.md)、[epic-4-work-events.jsonl](evidence/epic-4-work-events.jsonl) |
| **v7 反馈与 `bmb` 收口** | 响应 11-17 实测网页 9 项反馈（08:00—22:00、≥3 人、任意整分钟 schema v7）并落地 `bmad-doc-sync-audit` 门禁 | D-024、D-025、`bmad-doc-sync-audit` | [feedback-2026-11-17.md](evidence/feedback-2026-11-17.md)、[bmb-custom-workflow.md](bmb-custom-workflow.md) |

## 实验隔离与状态流转规则

- **实验 A 隔离**：3.1 与 3.2 完成后冻结共同基线 `b0ce58a9b66144db5a4b15f61376132fa3f210e4`，再在独立副本分别实施 2.5（X 组）与 3.3（Y 组），封存初稿后按同一标准评审，不提前实现实验目标。实验 B 按课程安排免做。
- **Ready / Done 定义**：
  - `ready-for-dev`：明确用户价值、FR/ADR 回指、可自动验证的 Given/When/Then 验收标准及共享接口契约；
  - `done`：正常与拒绝边界测试通过、独立评审发现闭环、验证证据入库，并执行 `bmad-doc-sync-audit` 确保文档同步。
- **版本化追踪**：每次真实状态流转写入 [sprint-status.yaml](../_bmad-output/implementation-artifacts/sprint-status.yaml) 并纳入 Git（累计 43+ 次状态提交），事件细粒度记录于 [story-events.jsonl](evidence/story-events.jsonl)。

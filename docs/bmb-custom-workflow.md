# 自定义 BMAD 工作流说明（`bmb` 加分项）

对照《BMAD 讲义＋作业》第 37 页加分项要求（“用 `bmb` 模块自定义一个工作流或智能体，并说明动机与实际效果”），本项目在 **BMAD Method 6.12.1** 技能与 `_bmad/custom/` 定制架构下，设计并落地了自定义文档-代码同步审计工作流 **`bmad-doc-sync-audit`**，并将其挂钩到 `bmad-build` 的完成门禁。

---

## 1. 设计动机：解决本项目真实踩中的“同步文档滞后”痛点

讲义第 30 页第六条经验明确警示“**同步文档是纪律**——改了实现就要回头改架构，否则后续故事会继续按已经失效的决策生成”，第 39 页也将“**实现了没回头改文档**”列为直接扣分红线。

在本项目 2026-11-17 响应网站试用反馈落地 **schema v7**（支持任意整分钟预约、每日 08:00—22:00 开放、最少 3 人）后，代码实现与 262 项 Python / 415 项 JS 测试全部一次跑通，但交付前全面核查暴露出严重的文档漂移：

- `project-context.md` 仍停留在 2026-11-15，继续把冲突机制写成“每 1800 秒一槽”“半点刻度”；
- `decision-log.md` 导语计数仍停在 23 条（实际 25 条），15 条已完成交付的决策标题仍挂着“待实现/待验证”；
- `retrospective.md` 正文仍写着“D-006/007/010/012/015/017 尚待实施”，且漏答了讲义第 12、29、40 页的多项核心问项；
- `docs/traceability.md` 与 `sprint-status.yaml`、`epic-4-work-events.jsonl` 未同步收口；
- 工作子目录存在 10 处相对链接失效，且 16 份活动文档/故事卡硬编码了开发者本机绝对路径（`/Users/...`）。

靠人工肉眼在几十份 Markdown 文件间逐一排查既耗时又极易遗漏，因此需要一个**确定性、可复跑、可嵌入 `bmad-build` 流程**的自定义同步门禁工作流。

---

## 2. 自定义工作流结构与 BMAD 6.12.1 集成

| 产物路径 | 作用 |
|---|---|
| [`.agents/skills/bmad-doc-sync-audit/SKILL.md`](../.agents/skills/bmad-doc-sync-audit/SKILL.md) | 遵循 BMAD v6.12.1 技能规范的工作流定义（含 On Activation、三步执行流程、Headless JSON 契约） |
| [`.agents/skills/bmad-doc-sync-audit/customize.toml`](../.agents/skills/bmad-doc-sync-audit/customize.toml) | 工作流默认定制面（`[workflow]` 配置结构，支持 `list_customizable_skills.py` 自动发现） |
| [`.agents/skills/bmad-doc-sync-audit/scripts/audit_doc_sync.py`](../.agents/skills/bmad-doc-sync-audit/scripts/audit_doc_sync.py) | 确定性审计引擎，执行 7 项代码-文档同步检查（只读扫描，绝不改动实验 A 封存包或历史 SHA 证据） |
| [`_bmad/custom/bmad-doc-sync-audit.toml`](../_bmad/custom/bmad-doc-sync-audit.toml) | 团队级定制覆写，声明本项目 v7 业务不变量与输出审计归档要求 |
| [`_bmad/custom/bmad-build.toml`](../_bmad/custom/bmad-build.toml) | 对核心 `bmad-build` 工作流的团队覆写：通过 `on_complete` 挂钩在每次构建收口时自动触发同步审计 |
| [`scripts/audit_doc_sync.py`](../scripts/audit_doc_sync.py) | 仓库级 CLI 入口（`.venv/bin/python -m scripts.audit_doc_sync --project-root .`） |
| [`tests/test_doc_sync_audit.py`](../tests/test_doc_sync_audit.py) | 单元测试，同时验证洁净仓库 `PASS` 与漂移夹具 `FAIL` 拦截能力 |

**BMAD 原生脚本验证**：
- `.venv/bin/python .agents/skills/bmad-customize/scripts/list_customizable_skills.py --project-root .` 成功识别 `bmad-doc-sync-audit` 与 `bmad-build` 均具备 `has_team_override: true`；
- `.venv/bin/python _bmad/scripts/resolve_customization.py --skill .agents/skills/bmad-doc-sync-audit --project-root . --key workflow` 正确合并默认配置与 `_bmad/custom/` 团队覆写。

---

## 3. 七项确定性检查与实测 Before / After 效果

审计脚本以当前真实代码（`booking_app/db.py` 的 `SCHEMA_VERSION` 与 `booking_app/schema.sql` 的 `start_at % 60 = 0`）作为权威事实源，核对全部活动 BMAD 文档：

| 检查维度 | 修复前基线（[before-sync.json](evidence/bmb-doc-sync-audit/before-sync.json)） | 修复后复跑（[after-sync.json](evidence/bmb-doc-sync-audit/after-sync.json)） | 拦截的实际问题 |
|---|---:|---:|---|
| 1. `schema_sync`（代码-规则同步） | **6 项错误** | **0** | 检出 `project-context.md` 滞留 `每1800秒一槽`、`半点同日30分钟至4h`、缺少 `v7` / `08:00—22:00` / `最少3人` / `任意整分钟` |
| 2. `decision_log`（决策计数与闭合） | **2 项错误** | **0** | 检出导语 23 条与正文 25 条不一致，以及 15 条已交付决策标题残留“待实现/待验证” |
| 3. `retrospective`（复盘完整度） | **7 项错误** | **0** | 检出“尚待实施”矛盾表述、缺少规划深度选档、反转条件、三篇课程文献及 `bmb` 评估 |
| 4. `traceability`（追踪时效性） | **2 项错误** | **0** | 检出缺少 D-024/D-025 映射，且 NFR-03 未指向最新 v7 性能证据 |
| 5. `sprint_status`（冲刺与 Epic 4 闭合） | **2 项错误** | **0** | 检出 `sprint-status.yaml` 残留 `open` 行动项及 `epic-4-work-events.jsonl` 漏记 `4-5-batch-maintenance` |
| 6. `markdown_links`（核心链接校验） | **10 项错误** | **0** | 检出 `prds/.../prd.md` 与 `briefs/.../brief.md` 冗余副本导致的 10 处断链 |
| 7. `portable_paths`（路径可移植性） | **16 项错误** | **0** | 检出 14 份故事卡与 2 份文档硬编码开发者本机绝对路径 `/Users/...` |
| **合计** | **`FAIL`（45 项错误）** | **`PASS`（0 项错误）** | 全部 7 类文档漂移实现一次性精准定位与回归验证 |

---

## 4. 复跑方式与局限性评估

```bash
# 复跑自定义同步审计工作流
.venv/bin/python -m scripts.audit_doc_sync --project-root .

# 复跑审计脚本自身单元测试
.venv/bin/python -m unittest tests/test_doc_sync_audit.py -v
```

**成本与局限**：脚本单次执行耗时不足 0.1 秒，无外部依赖、零 LLM Token 开销，适合挂接为每次提交或故事收尾的硬门禁。但其本质是结构与规则一致性检查，**无法替代人类审读语义质量**（例如无法自动判断某条决策理由是否合理、或实验结论是否深刻），因此在 BMAD 流程中与独立代码评审和人工复盘互补使用。

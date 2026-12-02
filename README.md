# 课题组活动与会议室预约

面向课题组及大组共用会议室的预约原型。学生提交申请，由所属导师审批；导师可直接预约。系统处理时间冲突、每周周期预约、取消确认和批量维修停用，并完整保存 BMAD 需求、架构、故事、敏捷冲刺、对照实验 A 与自定义 `bmb` 工作流过程材料。

**当前状态：** 预约、导师审批、8 周周期预约、取消确认和批量停用流程已全部落地（数据库 **schema v7**，支持任意整分钟预约、08:00—22:00 开放、最少 3 人）；**264 项 Python 测试与 415 项 JavaScript 测试全部通过**（0 失败、0 跳过），并在桌面与手机双视口完成 Chrome 浏览器验证；自定义同步审计门禁 `bmad-doc-sync-audit` 实测 **PASS（0 漂移）**。交付核对见 [核对表](docs/course-audit.md)，演示录屏见 [演示视频](demo/room-booking-demo.mp4)。

## 本地运行（评审机复现）

需要 Python 3.12.14、SQLite ≥ 3.51.3、可用的 `Asia/Shanghai` 时区和 `uv`。**建议务必通过下方 `uv python install 3.12.14` 安装运行环境**（自带 SQLite 3.53.1），以免部分系统自带旧版 Python 的 SQLite 低于 3.51.3 触发启动安全拦截。

### 方式一：交互式初始化启动（默认）

以下命令在仓库根目录执行；首次初始化空库会逐一隐藏输入五个合成演示账号的口令（至少 12 字符），不会内置或提交共享口令：

```bash
uv python install 3.12.14
uv sync --frozen --python 3.12.14
export BOOKING_DB_PATH="$PWD/instance/course-demo-v7.sqlite3"
uv run --frozen python -m scripts.init_demo
uv run --frozen python -m scripts.seed_demo_rooms
uv run --frozen waitress-serve --listen=127.0.0.1:8000 --threads=8 --call booking_app:create_app
```

### 方式二：使用私有 JSON 文件快速初始化（适合评审批量体验）

如需免去交互式逐个输入 5 次口令，可在仓库外临时创建权限为 `600` 的 JSON 文件（包含 `users` 列表，字段为 `username`、`display_name`、`role`、`password` 及学生必填的 `supervisor_username`），再传入 `--credentials-file`：

```bash
uv run --frozen python -m scripts.init_demo --credentials-file /tmp/demo-users.json
uv run --frozen python -m scripts.seed_demo_rooms
uv run --frozen waitress-serve --listen=127.0.0.1:8000 --threads=8 --call booking_app:create_app
```

打开 [本机登录页](http://127.0.0.1:8000/login)。默认合成账号为 `demo_teacher_a`、`demo_teacher_b`（导师），`demo_member_a`、`demo_member_b`（分别绑定对应导师的学生）和 `demo_admin`（管理员）。初始化和房间种子可重复运行，不覆盖已有账号口令或业务记录。`BOOKING_DB_PATH` 在初始化、种子和启动时须保持一致（未设置时默认 `instance/booking.sqlite3`）；私有配置文件与数据库均不提交仓库。

## 当前业务规则（schema v7）

- **申请与审批分离**：学生提交申请后零占用，须由其所属导师批准后才原子占用房间；导师本人可直接预约；管理员全局可见但不可代导师审批学生申请。
- **时间、容量与周期**：普通预约及周期首场须在未来 7 天内结束；会议室每日 08:00—22:00 开放，至少 3 人且不超过房间容量；起止支持任意整分钟（同日 30 分钟至 4 小时）。一次可申请每周同一时段最多 8 周，任一周冲突则整组保留待审、零占用并明确显示冲突日期。
- **取消与应急干预**：学生对已批准预约提出取消申请后仍占房，须本人导师在开始前确认才释放；周期预约获批后支持逐场取消。管理员填写原因可直接取消未结束预约。
- **批量维修停用**：管理员先预览维修受影响预约，一次填写原因并勾选确认后，在同一事务批量取消实际重叠预约并建立停用；预览后若占用集合变化须强制重预览；撤销停用绝不自动恢复旧预约。停用窗口保持未来 30 天。
- **隐私与边界**：共享日程仅返回房间、活动名、预约人、所属导师及占用状态（白名单）；学生看本人完整记录，导师看本人及所属学生，管理员看全部；课程期间保留全部历史不自动清理。系统仅约束已录入安排，无法阻止线下未登记的跨导师冲突。

## 团队成员与分工

- **郑俊豪（2601020043）**：需求基线（`product-brief.md`、`PRD.md`）、人机决策日志（`decision-log.md`）、网站试用反馈复核与仓库统筹。
- **刘茜雅（2601020041）**：系统架构与 8 项 ADR（`architecture.md`）、`project-context.md`、本地启动说明及功能/NFR 质量验证。
- **黄欣（2601020037）**：史诗故事拆分（`epics.md`）、两轮冲刺状态追踪、实验 A、过程复盘（`retrospective.md`）、`bmb` 自定义工作流与演示录屏统筹。

详细模块职责与验证记录见 [三人分工与项目验证](docs/team-contribution-plan.md)。

## 课程交付材料索引

| 内容 | 入口 |
|---|---|
| 需求与范围 | [产品简述](_bmad-output/planning-artifacts/product-brief.md)、[PRD v2](_bmad-output/planning-artifacts/PRD.md)、[规划深度与裁剪](docs/workflow-tailoring.md) |
| 架构与 8 项 ADR | [系统架构与 ADR](_bmad-output/planning-artifacts/architecture.md)、[实现规则 context](project-context.md) |
| 故事与版本化状态 | [史诗与故事](_bmad-output/planning-artifacts/epics.md)、[Sprint 状态看板](_bmad-output/implementation-artifacts/sprint-status.yaml) |
| 两次冲刺与复盘 | [Sprint 1 评审](docs/sprints/sprint-1-review.md)、[Sprint 2 评审](docs/sprints/sprint-2-review.md)、[完整过程复盘](retrospective.md) |
| 需求到测试追踪 | [双向追踪矩阵](docs/traceability.md)、[验证索引](docs/verification.md) |
| 人机决策日志 | [25 条决策日志](decision-log.md)、[原始意见摘录](docs/evidence/user-inputs.md) |
| 实验 A 与团队分工 | [实验 A 实测结果](docs/experiment-a-results.md)、[三人分工与验证](docs/team-contribution-plan.md) |
| 自定义工作流（加分项） | [`bmb` 同步审计工作流](docs/bmb-custom-workflow.md)、[Before/After 证据](docs/evidence/bmb-doc-sync-audit/after-sync.json) |
| 演示录屏与章节 | [播放演示视频](demo/room-booking-demo.mp4)、[章节时间表与取舍说明](docs/demonstration-plan.md) |

## 自动化验证与质量证据

```bash
# 全量 Python 单元测试与一致性/迁移/同步审计回归（264 项）
.venv/bin/python -m unittest discover -s tests -q

# 全量 JavaScript 前端交互与状态测试（415 项）
node --test tests/test_*js.cjs

# 自定义 BMAD 文档-代码同步审计门禁（bmb 加分项）
.venv/bin/python -m scripts.audit_doc_sync --project-root .

# 真实 Chrome 双视口（桌面 + 手机）端到端验证
.venv/bin/python -m scripts.verify_supervised_booking_browser \
  --browser-executable '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' \
  --output-dir work/rerun/epic-4-browser

# schema v7 真实 Waitress 停服重启持久化检查
.venv/bin/python -m scripts.verify_epic4_restart --output-dir work/rerun/epic-4-restart
```

测试全部使用独立临时库和合成账号，不修改演示库。详细验证归档见 [导师身份](docs/evidence/human-review/identity-verification.md)、[申请审批](docs/evidence/human-review/booking-verification.md)、[取消确认](docs/evidence/human-review/cancellation-verification.md)、[周期预约](docs/evidence/human-review/weekly-verification.md)、[批量停用](docs/evidence/human-review/maintenance-verification.md) 与 [v7 试用反馈验证](docs/evidence/feedback-2026-11-17.md)。当前 v7 版 NFR-03 在 7 天窗口、10 间会议室、1,000 条预约、10 并发客户端负载下测得 200 样本 **P95 = 19.772 ms、0 错误**（不外推为生产性能保证）。

## AI 使用声明

本项目遵循课程作业要求，使用 AI 编程助手协助完成 BMAD 文档起草、代码实现、测试编写、独立评审与演示录制：

- **主要工具与模型**：OpenAI Codex 桌面版（CLI `0.169.0-alpha.11.1`，会话配置模型 `gpt-6.2-sol`）结合 **BMAD Method 6.12.1**；终期文档同步审计、`bmb` 自定义工作流扩展与演示视频重构辅助使用 Antigravity。
- **人类决策与责任边界**：课题组真实场景、业务取舍及 8 项实质性推翻/修改方案（见 [decision-log.md](decision-log.md)）均由项目团队决定，并经实际网站试用提出 9 项修改反馈。
- **过程证据与贡献明细**：详见 [AI 使用与实际贡献说明](docs/ai-use-and-contributions.md) 及 [关键会话记录索引](docs/evidence/conversations/README.md)。

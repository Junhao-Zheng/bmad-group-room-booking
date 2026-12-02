# 课题组活动与会议室预约

面向课题组及大组共用会议室的预约原型（学生申请 → 所属导师审批；导师直接预约），完整落地冲突检测、8 周周期预约、取消确认与批量维修停用，并保存 BMAD-Method v6.12.1 需求、架构、冲刺、对照实验 A 与自建 `bmb` 工作流全过程证据。

> **Word 版项目说明文档（含小组成员名单、与 BMAD 智能体交互过程及最终文件结构）：** [`README.docx`](README.docx)
>
> **交付状态：** 数据库 **schema v7**（`08:00—22:00`、≥3 人、任意整分钟判重）；**264 项 Python + 415 项 JS 测试全通**；Chrome 桌面/手机双视口通过；`bmad-doc-sync-audit` 门禁 **PASS（0 漂移）**；[演示视频（6分53秒）](demo/room-booking-demo.mp4) · [交付核对表](docs/course-audit.md)。

## 小组成员名单与分工

| 学号 | 姓名 | 角色定位 | 核心负责范围 |
|---|---|---|---|
| `2601020043` | **郑俊豪** | 组长 / 产品与决策负责人 | 需求基线（Brief/PRD）、25 条决策日志、网站试用 9 项反馈复核与仓库统筹 |
| `2601020041` | **刘茜雅** | 架构与质量验证负责人 | 架构与 8 项 ADR、`project-context` 约束、本地复现文档与功能/性能验证 |
| `2601020037` | **黄欣** | 过程管理与实验复盘负责人 | 故事拆分与冲刺看板、对照实验 A、过程复盘、`bmb` 工作流与演示录屏统筹 |

详见 [三人分工与项目验证](docs/team-contribution-plan.md)。

## 与 BMAD 智能体的交互过程

本项目采用 BMAD 三档中的**完整方案设计**，遵循“**显式假设先行 → 人工业务推翻 + 实测迭代 → 自动门禁收口**”七阶段闭环（Word 版说明见 [`README.docx`](README.docx)，完整 25 条决策见 [decision-log.md](decision-log.md)）：

| 阶段 | 日期 | 调用技能 / 角色 | 关键人机交互与核心产出 |
|---|---|---|---|
| **0. 立项与裁剪** | 11-12 | `bmad-help` | 确立选题、保留实验 A / 免做实验 B，选定完整方案档 → [裁剪说明](docs/workflow-tailoring.md) |
| **1–2. 需求分析** | 11-12 | `product-brief` / `prd` / `ux` | 显式标注 11 条 `[ASSUMPTION]`，形成编号 FR 与可测 NFR → [PRD](_bmad-output/planning-artifacts/PRD.md) |
| **3. 架构与拆分** | 11-12 | `architecture` / `epics` / `sprint-planning` | 敲定 8 项 ADR（三镜头评审修复）、16 条代码约束与 12 故事 → [架构](_bmad-output/planning-artifacts/architecture.md) |
| **4. 冲刺与实验 A** | 11-12 | `bmad-build` / `code-review` / `retrospective` | 完成 Sprint 1–2（三镜头审查与真实返工）；在共同基线 `b0ce58a` 跑实验 A 并保留负结果 → [实验 A](docs/experiment-a-results.md) |
| **5. 业务推翻与变更** | 11-13~15 | `bmad-correct-course` / `bmad-build` | 复核 17 项规则并**实质推翻 7 项 AI 方案**（导师审批、7 天窗口、8 周周期、批量停用等），落地 Epic 4 → [变更方案](_bmad-output/planning-artifacts/sprint-change-proposal-2026-11-15.md) |
| **6. 网页实测与 v7** | 11-17 | 人工试用反馈 → 演进回归 | 提交 9 项截图反馈，推翻半小时刻度改为**任意整分钟判重**（第 8 项修改），升级至 **schema v7** → [反馈验证](docs/evidence/feedback-2026-11-17.md) |
| **7. `bmb` 定制与收口** | 11-24~12-02 | `bmad-customize` / `bmad-doc-sync-audit` | 自建文档-代码同步审计并挂钩 `bmad-build`（45→0 错）；补齐复盘三问/文献与实操演示视频 → [`bmb` 说明](docs/bmb-custom-workflow.md) |

## 最终完成的项目文件结构

```text
bmad-group-room-booking/
├── README.md                    # GitHub 首页概览
├── README.docx                  # Word 版完整课程项目说明文档
├── decision-log.md              # 25 条人机决策日志（含 8 次推翻 AI）
├── retrospective.md             # 5 项指标、实验 A、讲义三问与文献对照
├── project-context.md           # 技术栈基线与 16 条 v7 实现约束
├── pyproject.toml / uv.lock     # Python 3.12.14 依赖与锁定文件
│
├── _bmad/                       # BMAD 6.12.1 配置与 bmb 团队覆写
│   ├── config.toml & _config/   # 核心配置与内置技能清单
│   └── custom/                  # bmad-build / audit 团队定制钩子
├── .agents/skills/              # BMAD 技能包（含 bmad-doc-sync-audit/）
│
├── _bmad-output/
│   ├── planning-artifacts/      # Brief、PRD、架构 ADR、Epics、变更方案
│   └── implementation-artifacts/# sprint-status.yaml 与 17 份故事实施卡
│
├── booking_app/                 # 分层模块化单体 Web 应用
│   ├── __init__.py / db.py      # 应用工厂、运行时校验与写事务控制
│   ├── schema.sql               # SQLite schema v7 表结构与约束
│   ├── domain.py / dto.py       # 领域校验与白名单 DTO 脱敏输出
│   ├── auth.py / audit.py       # scrypt 认证、CSRF 与同事务审计
│   ├── services.py / web.py     # 预约、审批、周期、取消、停用与路由
│   ├── templates/               # 6 个 Jinja2 自动转义页面模板
│   └── static/                  # app.css 与 11 个前端交互模块
│
├── scripts/                     # 28 个初始化、迁移、审计与 NFR 验证脚本
├── tests/                       # 264 项 Python + 415 项 JS 自动化测试
├── docs/                        # 交付核对、追踪矩阵、分工与实验证据库
└── demo/room-booking-demo.mp4   # 6 分 53 秒、1440×900 实操演示视频
```

## 本地快速启动（评审机复现）

需 Python 3.12.14（建议用 `uv` 安装以自带 SQLite ≥ 3.51.3）与 `Asia/Shanghai` 时区；首次空库初始化会交互设置 5 个演示账号口令（≥12 位，不硬编码提交）：

```bash
uv python install 3.12.14
uv sync --frozen --python 3.12.14
export BOOKING_DB_PATH="$PWD/instance/course-demo-v7.sqlite3"
uv run --frozen python -m scripts.init_demo
uv run --frozen python -m scripts.seed_demo_rooms
uv run --frozen waitress-serve --listen=127.0.0.1:8000 --threads=8 --call booking_app:create_app
```

访问 [http://127.0.0.1:8000/login](http://127.0.0.1:8000/login)。内置合成账号：`demo_teacher_a`、`demo_teacher_b`（导师），`demo_member_a`、`demo_member_b`（对应学生），`demo_admin`（管理员）。

<details>
<summary>展开：免交互 JSON 批量初始化（方式二）</summary>

在仓库外新建权限 `600` 的私有 JSON（含 `users` 列表：`username`、`display_name`、`role`、`password` 及学生必填 `supervisor_username`）：

```bash
uv run --frozen python -m scripts.init_demo --credentials-file /tmp/demo-users.json
uv run --frozen python -m scripts.seed_demo_rooms
uv run --frozen waitress-serve --listen=127.0.0.1:8000 --threads=8 --call booking_app:create_app
```

</details>

<details>
<summary>展开：当前业务规则（schema v7）</summary>

- **申请与审批分离**：学生申请零占用，由所属导师批准后原子占房；导师本人可直接预约；管理员不可代批。
- **时间、容量与周期**：未来 7 天窗口；每日 `08:00—22:00`，≥3 人且不超容；起止支持任意整分钟（同日 30 分钟至 4 小时）；每周周期最多 8 周，任一周冲突则整组保留待审、零占用。
- **取消与应急干预**：学生对已批准预约提出取消申请后仍占房，须导师开始前确认才释放；周期预约支持逐场取消；管理员填原因可直接取消未结束预约。
- **批量维修停用**：管理员须先预览受影响预约，再一次确认在同事务内批量取消并设停用（未来 30 天窗口）；预览后状态变更须重预览；撤销停用不自动恢复旧预约。
- **隐私与边界**：共享日程白名单仅展示房间、活动名、预约人、所属导师与占用状态；课程期间保留全部历史记录（`D-021`）。

</details>

<details>
<summary>展开：自动化测试、门禁与性能复验命令</summary>

```bash
# Python 回归（264 项）与 JS 前端测试（415 项）
.venv/bin/python -m unittest discover -s tests -q
node --test tests/test_*js.cjs

# 自定义 BMAD 文档-代码同步审计门禁（bmb 加分项）
.venv/bin/python -m scripts.audit_doc_sync --project-root .

# Chrome 双视口端到端验证 & Waitress 重启持久化验证
.venv/bin/python -m scripts.verify_supervised_booking_browser \
  --browser-executable '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' \
  --output-dir work/rerun/epic-4-browser
.venv/bin/python -m scripts.verify_epic4_restart --output-dir work/rerun/epic-4-restart
```

当前 v7 版 NFR-03（7 天窗口、10 间会议室、1,000 条预约、10 并发、200 样本）实测 **P95 = 19.772 ms、0 错误**。详细证据索引见 [docs/verification.md](docs/verification.md)。

</details>

## 课程交付材料速查

| 交付类别 | 核心入口 |
|---|---|
| Word 总说明与核对 | [`README.docx`](README.docx) · [交付核对表](docs/course-audit.md) · [演示视频](demo/room-booking-demo.mp4)（[章节表](docs/demonstration-plan.md)） |
| 需求、架构与约束 | [Brief](_bmad-output/planning-artifacts/product-brief.md) · [PRD v2](_bmad-output/planning-artifacts/PRD.md) · [架构与 8 项 ADR](_bmad-output/planning-artifacts/architecture.md) · [project-context](project-context.md) |
| 冲刺、追踪与复盘 | [Epics](_bmad-output/planning-artifacts/epics.md) · [Sprint 状态](_bmad-output/implementation-artifacts/sprint-status.yaml) · [追踪矩阵](docs/traceability.md) · [过程复盘](retrospective.md) |
| 决策、实验与加分项 | [25 条决策日志](decision-log.md) · [实验 A](docs/experiment-a-results.md) · [`bmb` 自定义工作流](docs/bmb-custom-workflow.md) · [AI 贡献声明](docs/ai-use-and-contributions.md) |

## AI 使用声明

- **工具与版本**：OpenAI Codex 桌面版（CLI `0.169.0-alpha.11.1`，模型 `gpt-6.2-sol`）+ **BMAD Method 6.12.1**；终期同步审计、`bmb` 扩展与演示视频重构辅助使用 Antigravity。
- **人类责任边界**：真实选题、17 项政策取舍、8 项实质性推翻 AI 方案（[decision-log.md](decision-log.md)）及 9 项网站试用反馈均由小组成员独立决策。过程记录见 [AI 使用与实际贡献说明](docs/ai-use-and-contributions.md) 与 [会话证据索引](docs/evidence/conversations/README.md)。

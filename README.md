# 课题组活动与会议室预约

面向课题组及大组共用会议室的预约原型。学生提交申请，由所属导师审批；导师可直接预约。系统处理时间冲突、每周周期预约、取消确认和批量维修停用，并完整保存 BMAD 需求、架构、故事、敏捷冲刺、对照实验 A 与自定义 `bmb` 工作流过程材料。

**Word 版完整项目说明文档（含小组成员名单、与 BMAD 智能体交互全过程及最终文件结构）：** [`README.docx`](README.docx)

**当前状态：** 预约、导师审批、8 周周期预约、取消确认和批量停用流程已全部落地（数据库 **schema v7**，支持任意整分钟预约、08:00—22:00 开放、最少 3 人）；**264 项 Python 测试与 415 项 JavaScript 测试全部通过**（0 失败、0 跳过），并在桌面与手机双视口完成 Chrome 浏览器验证；自定义同步审计门禁 `bmad-doc-sync-audit` 实测 **PASS（0 漂移）**。交付核对见 [核对表](docs/course-audit.md)，演示录屏见 [演示视频](demo/room-booking-demo.mp4)。

---

## 小组成员名单与分工

| 学号 | 姓名 | 角色定位 | 主负责模块与交付产物 |
|---|---|---|---|
| `2601020043` | **郑俊豪** | 组长 / 产品与决策负责人 | 需求基线（`product-brief.md`、`PRD.md`）、25 条人机决策日志（`decision-log.md`）、网站试用 9 项反馈复核与仓库统筹 |
| `2601020041` | **刘茜雅** | 架构与质量验证负责人 | 系统架构与 8 项 ADR（`architecture.md`）、16 条实现约束（`project-context.md`）、本地启动说明及功能/NFR-01—04 验证 |
| `2601020037` | **黄欣** | 过程管理与实验复盘负责人 | 史诗故事拆分（`epics.md`）、冲刺追踪（`sprint-status.yaml`）、实验 A、过程复盘（`retrospective.md`）、`bmb` 工作流与演示录屏统筹 |

详细模块职责与项目验证记录见 [三人分工与项目验证](docs/team-contribution-plan.md)。

---

## 与 BMAD 智能体的交互过程

本项目在 BMAD 三档规划深度中选用**完整方案设计**，采用“**显式假设基线先行 → 人工逐项业务推翻 + 真实网页试错迭代 → 自定义门禁收口**”的七阶段人机协同流程（详细图文表格说明见 [`README.docx`](README.docx) 与 [decision-log.md](decision-log.md)）：

| 阶段与日期 | 调用的 BMAD 技能 / 智能体 | 人类决策与关键交互 | 核心产出与闭环结果 |
|---|---|---|---|
| **0. 立项与裁剪**<br>2026-11-12 | 作业解读、`bmad-help` | 确立课题组会议室预约选题、并发痛点、实验 B 免做与实验 A 保留（`D-001`—`D-004`），选定“完整方案设计”档 | [course-scope.md](docs/course-scope.md)、[workflow-tailoring.md](docs/workflow-tailoring.md) |
| **1–2. 分析与需求**<br>2026-11-12 | `bmad-product-brief`、`bmad-prd`、`bmad-ux` | 明确范围与范围外边界，所有 AI 首版规则显式标记 `[ASSUMPTION H-01—11]`，形成编号 FR 与可测 NFR | [product-brief.md](_bmad-output/planning-artifacts/product-brief.md)、[PRD.md](_bmad-output/planning-artifacts/PRD.md)、UX 规范 |
| **3. 架构与拆分**<br>2026-11-12 | `bmad-architecture`、`bmad-create-epics-and-stories`、`bmad-sprint-planning` | 敲定 8 条带被否决备选的 ADR（经三镜头独立架构评审修复），拆分 3 史诗 12 故事、16 条 `project-context` 规则并过就绪门禁 | [architecture.md](_bmad-output/planning-artifacts/architecture.md)、[epics.md](_bmad-output/planning-artifacts/epics.md)、[project-context.md](project-context.md)、[sprint-status.yaml](_bmad-output/implementation-artifacts/sprint-status.yaml) |
| **4. 两轮冲刺与实验 A**<br>2026-11-12 | `bmad-build`、`bmad-code-review`、`bmad-retrospective` | 逐故事在隔离上下文实现并经 Blind/Edge/Verification 三镜头审查与真实重开返工；在 3.1/3.2 冻结共同基线 `b0ce58a` 执行实验 A（X=2.5 管理员取消 vs Y=3.3 撤销停用），封存初稿并诚实保留负结果（X 较慢 81s）与三类效度分析 | 标签 `sprint-1` / `sprint-2`、[实验 A 结果](docs/experiments/run-20261112/README.md) |
| **5. 逐项业务推翻与 Epic 4**<br>2026-11-13 至 11-15 | `bmad-correct-course`、`bmad-build` | 结合真实用房冲突逐项复核 17 项政策，**实质推翻 7 项 AI 初始方案**（`D-005` 大组共享、`D-006` 导师审批、`D-007` 7 天窗口、`D-010` 取消确认、`D-012` 共享显导师、`D-015` 预览批量停用、`D-017` 最多 8 周周期），批准统一变更方案并落地 Epic 4 五故事（4.1—4.5） | [PRD v2](_bmad-output/planning-artifacts/PRD.md)（FR-01—24）、[变更方案](_bmad-output/planning-artifacts/sprint-change-proposal-2026-11-15.md)、4.1—4.5 验收证据 |
| **6. 真实网页试用与 v7 升级**<br>2026-11-17 | 人工实测反馈 → 架构演进与回归 | 亲自试用运行网站提交含截图的 9 项 Word 问题清单，确立每日 08:00—22:00 开放、最少 3 人（`D-024`），并**推翻半小时刻度改为任意整分钟精确区间判重**（`D-025`，第 8 项实质修改） | **schema v7**、v6→v7 迁移、[feedback-2026-11-17.md](docs/evidence/feedback-2026-11-17.md)、NFR-03 P95 = 19.772 ms |
| **7. `bmb` 自定义门禁与收口**<br>2026-11-24 至 12-02 | `bmad-customize`、自定义技能 `bmad-doc-sync-audit` | 针对 v7 改代码后文档漂移痛点定制同步审计工作流并挂钩 `_bmad/custom/bmad-build.toml`，Before 检出 45 错 → After 0 错 PASS；补齐复盘三问/三篇文献并录制 6 分 53 秒 15 章节演示视频 | [bmb-custom-workflow.md](docs/bmb-custom-workflow.md)、[retrospective.md](retrospective.md)、[demo/room-booking-demo.mp4](demo/room-booking-demo.mp4) |

---

## 最终完成的项目文件结构

```text
bmad-group-room-booking/
├── README.md                                 # GitHub 首页说明
├── README.docx                               # Word 版完整课程项目说明文档（含成员名单、交互过程与文件结构）
├── decision-log.md                           # 25 条人机决策日志（含 8 项实质推翻 AI 记录）
├── retrospective.md                          # 五项过程指标、实验 A 效度结论、讲义三问与三篇文献对照
├── project-context.md                        # 技术栈基线与 16 条 schema v7 硬性实现约束
├── pyproject.toml / uv.lock / .python-version# Python 3.12.14 依赖与锁定文件
│
├── _bmad/                                    # BMAD Method 6.12.1 配置与团队级定制
│   ├── config.toml & _config/                # 核心配置、内置智能体与技能清单
│   └── custom/                               # bmb 团队覆写（config.toml / bmad-doc-sync-audit.toml / bmad-build.toml）
├── .agents/skills/                           # BMAD 技能包（含自定义同步审计技能 bmad-doc-sync-audit/）
│
├── _bmad-output/
│   ├── planning-artifacts/                   # product-brief.md、PRD.md、architecture.md、epics.md、就绪门禁、变更方案、UX 与 Spine
│   └── implementation-artifacts/             # sprint-status.yaml（43+ 次提交）、17 份故事实施卡（1-1 ~ 4-5）与史诗复盘
│
├── booking_app/                              # 分层模块化单体 Web 应用源码
│   ├── __init__.py / db.py / schema.sql      # 应用工厂、运行时校验、BEGIN IMMEDIATE 写事务与 schema v7 约束
│   ├── domain.py / dto.py / auth.py / audit.py # 领域校验、白名单 DTO、scrypt/8h 会话/CSRF 与同事务唯一审计
│   ├── services.py / applications.py / cancellations.py / maintenance.py / web.py # 预约、审批、8 周周期、取消、批量停用与路由
│   ├── templates/                            # 6 个 Jinja2 自动转义页面模板（base、login、home、my、applications、admin）
│   └── static/                               # app.css + 11 个纯文本安全渲染前端 JS 模块
│
├── scripts/                                  # 28 个初始化、种子、备份、迁移、指标复算、audit_doc_sync 与 NFR 验证脚本
├── tests/                                    # 29 组 Python（264 项）+ 11 组 JS（415 项）自动化测试
├── docs/                                     # 交付核对、双向追踪矩阵、验证索引、分工与 AI 声明、实验 A 封存与会话证据库
└── demo/
    └── room-booking-demo.mp4                 # 6 分 53 秒、1440×900、15 章节实操演示与片尾复盘视频
```

---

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

## 课程交付材料索引

| 内容 | 入口 |
|---|---|
| Word 版项目总说明 | [`README.docx`](README.docx)（成员名单、与 BMAD 交互过程、最终文件结构与运行指引） |
| 需求与范围 | [产品简述](_bmad-output/planning-artifacts/product-brief.md)、[PRD v2](_bmad-output/planning-artifacts/PRD.md)、[规划深度与裁剪](docs/workflow-tailoring.md) |
| 架构与 8 项 ADR | [系统架构与 ADR](_bmad-output/planning-artifacts/architecture.md)、[实现规则 context](project-context.md) |
| 故事与版本化状态 | [史诗与故事](_bmad-output/planning-artifacts/epics.md)、[Sprint 状态看板](_bmad-output/implementation-artifacts/sprint-status.yaml) |
| 两次冲刺与复盘 | [Sprint 1 评审](docs/sprints/sprint-1-review.md)、[Sprint 2 评审](docs/sprints/sprint-2-review.md)、[完整过程复盘](retrospective.md) |
| 需求到测试追踪 | [双向追踪矩阵](docs/traceability.md)、[验证索引](docs/verification.md) |
| 人机决策日志 | [25 条决策日志](decision-log.md)、[原始意见摘录](docs/evidence/user-inputs.md) |
| 实验 A 与团队分工 | [实验 A 实测结果](docs/experiment-a-results.md)、[三人分工与验证](docs/team-contribution-plan.md) |
| 自定义工作流（加分项） | [`bmb` 同步审计工作流](docs/bmb-custom-workflow.md)、[Before/After 证据](docs/evidence/bmb-doc-sync-audit/after-sync.json) |
| 演示录屏与章节 | [播放演示视频](demo/room-booking-demo.mp4)、[章节时间表与说明](docs/demonstration-plan.md) |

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

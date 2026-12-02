# 课程交付核对表

依据《BMAD 讲义＋作业》第 12、29、32–40 页及课程补充安排（实验 B 免做、不再下发课堂临时变更）逐项核对当前仓库交付状态。

## 1. 十份必交产物与加分项核对

| 讲义要求 | 仓库交付物 | 核对结果 |
|---|---|---|
| 1. `product-brief.md`（真实问题、目标用户、成功度量、范围外） | [product-brief.md](../_bmad-output/planning-artifacts/product-brief.md)、[user-inputs.md](evidence/user-inputs.md) | 🟢 齐备：已记录真实课题组场景（实验楼共用会议室、微信群通知偶撞期）与大组共享范围变更（D-005） |
| 2. `PRD.md`（编号 FR、≥2 条可测 NFR、范围外） | [PRD.md](../_bmad-output/planning-artifacts/PRD.md)（v2：FR-01—24、NFR-01—04） | 🟢 齐备：已涵盖 Epic 4 审批/周期/批量停用及 v7 任意分钟/08:00—22:00/最少 3 人条款 |
| 3. `architecture.md`（≥5 条 ADR，均含被否决备选与理由） | [architecture.md](../_bmad-output/planning-artifacts/architecture.md)（8 条 ADR） | 🟢 齐备：8 条 ADR 均列明被否决备选与代价，顶部已同步 schema v7 任意分钟精确区间判重说明 |
| 4. `epics.md` + 故事卡（≥3 史诗、≥12 故事、可测 AC） | [epics.md](../_bmad-output/planning-artifacts/epics.md)、`_bmad-output/implementation-artifacts/` | 🟢 齐备：原 3 史诗 12 故事 + Epic 4 五故事均具备 Given/When/Then 验收标准，活动故事卡路径已去本机硬编码 |
| 5. `project-context.md`（技术栈版本 + ≥8 条具体规则） | [project-context.md](../project-context.md)（16 条规则） | 🟢 齐备：已同步至 schema v7、任意整分钟、08:00—22:00、最少 3 人及同步审计门禁 |
| 6. `sprint-status.yaml`（纳入 Git 多次提交流转） | [sprint-status.yaml](../_bmad-output/implementation-artifacts/sprint-status.yaml) | 🟢 齐备：Git 保留 43+ 次真实状态流转与返工记录，全部行动项已闭环 |
| 7. 源码 + 测试（按 README 可运行，每条 NFR 有测试证据） | [booking_app/](../booking_app/)、[tests/](../tests/)、[verification.md](verification.md) | 🟢 齐备：264 项 Python + 415 项 JS 测试全部通过（0 跳过）；v7 双视口 Chrome、重启持久化、迁移及 NFR-03（P95 = 19.772 ms）齐备 |
| 8. `decision-log.md`（≥15 条，≥5 条否决/实质修改 AI 输出） | [decision-log.md](../decision-log.md) | 🟢 齐备：25 条人类决定，其中 **8 项实质修改**（D-005/006/007/010/012/015/017/025）全部完成代码实现与验收闭环 |
| 9. `retrospective.md`（五项指标 + 实验 A 结论 + 讲义三问与文献） | [retrospective.md](../retrospective.md)、[experiment-a-results.md](experiment-a-results.md) | 🟢 齐备：涵盖规划深度三档分析、五项指标、实验 A 诚实负结果与反转条件、5 条规则拦截实证、Brooks/Scrum Guide/Nygard 文献对照；实验 B 注明免做 |
| 10. `README.md` + `README.docx` + 演示录屏 + AI 声明与分工 | [README.md](../README.md)、[README.docx](../README.docx)、[room-booking-demo.mp4](../demo/room-booking-demo.mp4)、[demonstration-plan.md](demonstration-plan.md)、[team-contribution-plan.md](team-contribution-plan.md) | 🟢 齐备：已交付 Word 版与 Markdown 版双份总说明（含三位同学姓名学号分工、BMAD 交互全过程、最终项目文件结构、启动指引与工具模型披露）；15 章节演示录屏已完成 |
| 加分项：`bmb` 自定义工作流或智能体（≤5 分） | [bmb-custom-workflow.md](bmb-custom-workflow.md)、[bmad-doc-sync-audit](../.agents/skills/bmad-doc-sync-audit/SKILL.md) | 🟢 已完成：定制文档-代码同步审计工作流并挂钩 `_bmad/custom/bmad-build.toml`，实测 Before（45 错误）→ After（0 错误 PASS） |

## 2. 核心业务变更验收闭环

| 人类决定 | 落地代码与验证证据 |
|---|---|
| D-005：大组共享预约 | [d005-verification.md](evidence/human-review/d005-verification.md) |
| D-006/007/012/013/018：导师归属、学生申请审批、7 天窗口、共享导师、详情分级 | [identity-verification.md](evidence/human-review/identity-verification.md)、[booking-verification.md](evidence/human-review/booking-verification.md) |
| D-010/011/014：学生取消需本人导师开始前确认、管理员应急干预 | [cancellation-verification.md](evidence/human-review/cancellation-verification.md) |
| D-017/022/023：每周最多 8 周、整组原子审批、导师直订 | [weekly-verification.md](evidence/human-review/weekly-verification.md) |
| D-015/016：预览后一次原因原子批量取消并停用、撤销不恢复 | [maintenance-verification.md](evidence/human-review/maintenance-verification.md) |
| D-024/025：08:00—22:00、至少 3 人、预约任意整分钟与 schema v7 | [feedback-2026-11-17.md](evidence/feedback-2026-11-17.md) |

## 3. 边界与透明说明

1. **实验 B 免做**：按课程安排豁免，不虚构临时变更实验。
2. **课堂里程碑**：M1/M2 为原讲义课堂检查点，仓库保留真实规划、就绪门禁与版本提交，不事后倒填课堂日期。
3. **本机原型定位**：所有测试与录屏采用合成演示账号与独立临时库，不声称公网生产 SLA 或真实课题组全面推广结果。
4. **最终人工事项**：见 [终期答辩与人工核对清单](final-human-tasks.md)（建议答辩前由另两位成员各自按 README 复跑并补交真实复核 commit）。

# 需求与验收追踪矩阵

本追踪矩阵建立 **FR / NFR → ADR → 故事 / 变更 → 自动化测试与验证证据** 的完整双向链路。第一部分保留原 12 个故事的规划基线与当时证据；第二部分给出当前 **PRD v2 + Epic 4 + schema v7（任意分钟 / 开放时段 / 人数下限）** 的现行规则与最新验证映射。历史证据只对应其当时源码版本，跨版本测试总数不相加。

## 1. 原 12 故事基线追踪（Sprint 1 & Sprint 2）

| 需求 | 主要设计依据 | 故事 | 主要验证入口 |
|---|---|---|---|
| FR-01 预置账号 | ADR-05/08 | 1.1 | `test_auth` 初始化/重复初始化、`verify_auth_http`；[用例](../tests/test_auth.py) / [证据](evidence/story-1.1-verification.md) |
| FR-02 登录 | ADR-05 | 1.1 | `test_auth` 凭证/会话轮换、`test_auth_js`、真实 HTTP 及浏览器；[用例](../tests/test_auth.py) / [证据](evidence/story-1.1-post-review-verification.md) |
| FR-03 会话退出 | ADR-05 | 1.1；后续写入复核 | 过期/退出/旧 cookie/独立会话、锁后时刻测试；[用例](../tests/test_auth.py) / [证据](evidence/story-1.1-post-review-verification.md) |
| FR-04 服务端授权 | ADR-05/06 | 全部业务故事 | 每条 API 的匿名/失效/member A/B/admin 权限矩阵；[用例](../tests/test_audit.py) / [证据](evidence/story-3.4-verification.md) |
| FR-05 目录 | ADR-01/06 | 1.2 | `test_room_schedule` 稳定排序/精确 Room DTO/空目录；[用例](../tests/test_room_schedule.py) / [证据](evidence/story-1.2-verification.md) |
| FR-06 可用性 | ADR-02/03 | 1.3 | `test_availability`、`verify_availability_performance`；[用例](../tests/test_availability.py) / [证据](evidence/story-1.3-reviewed-verification.md) |
| FR-07 共享日程 | ADR-02/06 | 1.2 | `test_room_schedule` 半开区间/跨日/隐私及浏览器；[用例](../tests/test_room_schedule.py) / [证据](evidence/story-1.2-verification.md) |
| FR-08 创建 | ADR-01/03/07 | 2.1 | `test_create_booking`、`verify_create_booking_http`；[用例](../tests/test_create_booking.py) / [证据](evidence/story-2.1-verification.md) |
| FR-09 时间边界 | ADR-02 | 1.3/2.1 | 严格时间、当前/窗口/时长/午夜边界（现行规则见下表 v7）；[用例](../tests/test_create_booking.py) / [证据](evidence/story-2.1-verification.md) |
| FR-10 人数 | ADR-03 | 1.3/2.1 | 纯 JSON 整数/等容量/超容量/大整数拒绝（现行下限 3 人见下表）；[用例](../tests/test_create_booking.py) / [证据](evidence/story-2.1-verification.md) |
| FR-11 互斥 | ADR-03 | 2.1/2.4/3.2/3.3 | 不同意图 20 并发、完整互斥、预约对停用竞争；[用例](../tests/test_create_booking.py) / [证据](evidence/story-3.2-verification.md) |
| FR-12 重放 | ADR-04 | 2.2 | 相同意图 20 并发、取消/开始后重放、响应丢失；[用例](../tests/test_replay_intent.py) / [证据](evidence/story-2.2-verification.md) |
| FR-13 个人记录 | ADR-02/06 | 2.3 | 四态/边界/排序/本人及管理员详情；[用例](../tests/test_personal_history.py) / [证据](evidence/story-2.3-verification.md) |
| FR-14 本人取消 | ADR-07 | 2.4 | 所有权合并 404/开始期限/重复/槽释放/回滚（学生取消现行见 4.3）；[用例](../tests/test_member_cancel.py) / [证据](evidence/story-2.4-verification.md) |
| FR-15 管理干预 | ADR-07 | 2.5（实验 X） | 原因/权限/结束期限/幂等/并发取消竞争；[用例](../tests/test_admin_cancel.py) / [证据](evidence/story-2.5-verification.md) |
| FR-16 资源维护 | ADR-01/07 | 3.1 | 字段/唯一组合/稳定 ID/原子审计；[用例](../tests/test_room_management.py) / [证据](evidence/story-3.1-verification.md) |
| FR-17 容量保护 | ADR-03/07 | 3.1 | 未结束含进行中保护、预约对降容量 20 轮；[用例](../tests/test_room_management.py) / [证据](evidence/story-3.1-verification.md) |
| FR-18 停用 | ADR-03/07 | 3.2 | 跨日/窗口/冲突不覆盖、预约对停用 20 轮（批量维护现行见 4.5）；[用例](../tests/test_maintenance_block.py) / [证据](evidence/story-3.2-verification.md) |
| FR-19 撤销 | ADR-07 | 3.3（实验 Y） | 原因/结束期限/幂等/槽释放/历史及回滚；[用例](../tests/test_block_revoke.py) / [证据](evidence/story-3.3-verification.md) |
| FR-20 管理查询 | ADR-02/06 | 3.2 | 房间/日期/四态筛选与精确 Full DTO；[用例](../tests/test_maintenance_block.py) / [证据](evidence/story-3.2-verification.md) |
| FR-21 操作记录 | ADR-07/08 | 2.1 起全部写入；3.4 查询 | 每转换恰一次、完整事实快照、故障全回滚、管理员筛选；[用例](../tests/test_audit.py) / [证据](evidence/story-3.4-verification.md) |
| FR-22 失败恢复 | ADR-01/04/06/07 | 全部交互故事 | 标准错误码/安全正文/保留输入/20 秒超时/不自动重提；[用例](../tests/test_booking_js.cjs) / [证据](evidence/story-2.2-verification.md) |
| NFR-01 一致性 | ADR-03/04/07 | 2.1/2.2/2.4/2.5/3.1/3.2 | 两组 20 请求、三种双请求竞争各 20 轮及最终数据库；[用例](../tests/test_create_booking.py) / [证据](evidence/story-3.4-verification.md) |
| NFR-02 认证安全隐私 | ADR-05/06 | 1.1 起全部业务 | 全路由身份矩阵、Origin/CSRF、XSS 文本、哈希及敏感信息检查；[用例](../tests/test_audit.py) / [证据](evidence/story-3.4-verification.md) |
| NFR-03 查询性能（v1 基线） | ADR-02/03/08 | 1.3 | 固定 10 房间 1000 记录、10 客户端、20 预热 200 实测（v7 最新实测见下表）；[用例](../tests/test_availability_performance.py) / [证据](evidence/story-1.3-reviewed-verification.md) |
| NFR-04 持久追溯 | ADR-04/07/08 | 3.4 整体验收 | 实际停进程、新 PID 重启、字段/数量/事件关联比对、旧意图及审计失败；[用例](../tests/test_audit.py) / [证据](evidence/story-3.4-verification.md) |

---

## 2. 现行规则追踪（Epic 4 + schema v7 试用反馈修订 + `bmb` 同步门禁）

| 现行需求 / 决策 | 设计依据 | 故事 / 迭代 | 主要测试与验证证据 |
|---|---|---|---|
| FR-01/04、D-018 预置导师账号、学生归属触发器及三角色权限 | ADR-05/06/08 | 4.1 | [identity-verification.md](evidence/human-review/identity-verification.md)、[test_supervisor_identity.py](../tests/test_supervisor_identity.py)、[test_auth.py](../tests/test_auth.py) |
| FR-06—13/20/23、D-006/007/012/013/023 学生申请零占用、本人导师审批、7 天窗口、共享导师字段与详情分级 | ADR-02/03/06/07 | 4.2 | [booking-verification.md](evidence/human-review/booking-verification.md)、[test_supervised_booking.py](../tests/test_supervised_booking.py) |
| FR-14/15/21、D-010/011/014 学生取消申请与导师开始前确认、拒绝可重提、管理员应急直取消 | ADR-03/07 | 4.3 | [cancellation-verification.md](evidence/human-review/cancellation-verification.md)、[test_supervised_cancellation.py](../tests/test_supervised_cancellation.py) |
| FR-08—13/23/24、D-017/022 首场 7 天内、每周最多 8 周、整批原子审批、冲突留待审并示冲突日、逐场取消 | ADR-02/03/04/07 | 4.4 | [weekly-verification.md](evidence/human-review/weekly-verification.md)、[test_weekly_applications.py](../tests/test_weekly_applications.py) |
| FR-18/19/21、D-015/016 维修影响预览、一次原因原子批量取消并停用、集合变化重预览、撤销不恢复 | ADR-03/07 | 4.5 | [maintenance-verification.md](evidence/human-review/maintenance-verification.md)、[test_batch_maintenance.py](../tests/test_batch_maintenance.py) |
| FR-06/08/09/10/11/13、D-024/D-025 每日 08:00—22:00 开放、最少 3 人、预约任意整分钟精确半开区间判重、列表筛选与 schema v7 显式备份迁移 | ADR-02/03/08（v7 演进） | v7 试用反馈迭代（2026-11-17） | [feedback-2026-11-17.md](evidence/feedback-2026-11-17.md)、[test_minute_migration.py](../tests/test_minute_migration.py)、[test_availability.py](../tests/test_availability.py)、[browser-result.json](evidence/human-review/minute-precision/browser-result.json) |
| NFR-01/02/04（v7 现行）竞争批准、跨导师权限隔离、故障回滚、v7 真实 Waitress 重启与持久化 | ADR-03/05/06/07/08 | 4.1—4.5 + v7 | [restart-result.json](evidence/human-review/minute-precision/restart-result.json)、[verification.md](verification.md) |
| NFR-03（v7 现行）7 天窗口、任意分钟区间查询性能（10 房间、1000 记录、10 并发客户端、200 样本 P95 = 19.772 ms，0 错误） | ADR-02/03/08 | v7 性能回归 | [minute-precision/performance-result.json](evidence/human-review/minute-precision/performance-result.json)（原 v6 16.893 ms 证据保留于 [epic4-performance](evidence/human-review/epic4-performance/README.md)） |
| 课程过程门禁（加分项）变更后文档-代码同步审计 `bmad-doc-sync-audit` | `_bmad/custom/` 定制 | `bmb` 自定义工作流 | [bmb-custom-workflow.md](bmb-custom-workflow.md)、[test_doc_sync_audit.py](../tests/test_doc_sync_audit.py)、[before-sync.json](evidence/bmb-doc-sync-audit/before-sync.json) / [after-sync.json](evidence/bmb-doc-sync-audit/after-sync.json) |

现行需求条文以 [PRD v2](../_bmad-output/planning-artifacts/PRD.md) 与 [project-context.md](../project-context.md) 为唯一权威基线；实验 X/Y 初稿与后续产品修补分开保存。

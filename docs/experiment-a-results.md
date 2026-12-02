# 实验 A 结果入口

[完整实测结果、干扰因素控制核对与效度评估](experiments/run-20261112/README.md) 是实验 A 的权威入口；[预登记协议](experiments/experiment-a-protocol.md) 与 [派发前输入清单](experiments/frozen-inputs/input-manifest.json) 独立封存。

- **冻结初稿实测**：X（完整 BMAD，故事 2.5 管理员取消预约）与 Y（仅口述需求，故事 3.3 撤销停用）各经 1 次初始实现，均通过 A1—A9 统一评审（9/9）与 17 项可执行检查，均无 `project-context` 违规或 ADR 冲突。回合耗时 X 为 711.163 秒、Y 为 630.150 秒（Y − X = −81.013 秒，X 较慢），单故事维度未测出 BMAD 返工节省。
- **控制与效度边界**：两组同日（2026-11-12）、同宿主与同模型配置（Codex 桌面版 CLI `0.169.0-alpha.11.1` / `gpt-6.2-sol`）、同一父代理固定协议派发并先封存后同标准评分；报告按内部效度、构造效度（共享既有代码基线的隐含上下文泄漏）与外部效度（AI 父代理派发与 n=2 样本量限制）三层完整披露局限。
- **与后续评审分离**：初稿统一评审之后更严格的三镜头产品质量审查另见 [2.5 审查](evidence/reviews/story-2.5-review.md) 与 [3.3 审查](evidence/reviews/story-3.3-review.md)，不回填倒改冻结初稿分数；实验 B 按课程安排免做。

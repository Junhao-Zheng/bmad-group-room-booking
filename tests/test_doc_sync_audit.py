"""Unit tests for the custom BMAD workflow skill `bmad-doc-sync-audit`."""

from pathlib import Path
import tempfile
import unittest

from scripts.audit_doc_sync import run_audit


class DocSyncAuditTest(unittest.TestCase):
    def _make_clean_repo(self, root: Path) -> None:
        (root / "booking_app").mkdir(parents=True)
        (root / "booking_app" / "db.py").write_text("SCHEMA_VERSION = 7\n", encoding="utf-8")
        (root / "booking_app" / "schema.sql").write_text(
            "CREATE TABLE reservations (start_at INTEGER CHECK (start_at % 60 = 0));\n",
            encoding="utf-8",
        )
        (root / "README.md").write_text("# Demo\nschema v7\n", encoding="utf-8")
        (root / "project-context.md").write_text(
            "schema v7，08:00—22:00，最少3人，任意整分钟预约。\n",
            encoding="utf-8",
        )
        (root / "decision-log.md").write_text(
            "# 决策日志\n\n当前2条记录。\n\n## D-001 2026-11-12 范围确认\n\n## D-002 2026-11-17 任意分钟\n",
            encoding="utf-8",
        )
        (root / "retrospective.md").write_text(
            "规划深度选完整方案设计。反转条件看故事数和变更频率。规则13拦住过缺陷。"
            "引用 Brooks No Silver Bullet、Scrum Guide、Nygard。自定义 bmad-doc-sync-audit (bmb)。\n",
            encoding="utf-8",
        )
        (root / "docs" / "evidence").mkdir(parents=True)
        (root / "docs" / "traceability.md").write_text(
            "D-024 D-025 证据见 feedback-2026-11-17.md 与 minute-precision/performance-result.json。\n",
            encoding="utf-8",
        )
        (root / "docs" / "evidence" / "epic-4-work-events.jsonl").write_text(
            "\n".join([
                '{"story":"4-1-supervisor-identity"}',
                '{"story":"4-2-supervised-booking"}',
                '{"story":"4-3-supervised-cancellation"}',
                '{"story":"4-4-weekly-applications"}',
                '{"story":"4-5-batch-maintenance"}',
            ]) + "\n",
            encoding="utf-8",
        )
        impl = root / "_bmad-output" / "implementation-artifacts"
        impl.mkdir(parents=True)
        (impl / "sprint-status.yaml").write_text("action_items:\n  - status: done\n", encoding="utf-8")

    def test_clean_repo_passes_gate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_clean_repo(root)
            report = run_audit(root)
            self.assertEqual(report["gate"], "PASS")
            self.assertEqual(report["summary"]["errors"], 0)

    def test_detects_schema_drift_stale_docs_broken_links_and_abs_paths(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._make_clean_repo(root)
            (root / "project-context.md").write_text(
                "每1800秒一槽，半点同日30分钟至4h。\n", encoding="utf-8"
            )
            (root / "decision-log.md").write_text(
                "# 决策日志\n\n当前1条记录。\n\n## D-001 确认（待实现）\n\n## D-002 变更\n",
                encoding="utf-8",
            )
            (root / "retrospective.md").write_text("功能尚待实施。\n", encoding="utf-8")
            (root / "README.md").write_text(
                "# Demo\nschema v7\n[坏链](docs/missing.md)\n/Users/tester/repo/a.md\n",
                encoding="utf-8",
            )
            report = run_audit(root)
            self.assertEqual(report["gate"], "FAIL")
            checks = {item["check"] for item in report["findings"]}
            self.assertTrue({"schema_sync", "decision_log", "retrospective", "markdown_links", "portable_paths"}.issubset(checks))


if __name__ == "__main__":
    unittest.main()

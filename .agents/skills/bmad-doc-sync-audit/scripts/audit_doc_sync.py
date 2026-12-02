"""Deterministic BMAD document-code synchronization auditor for bmad-doc-sync-audit."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def check_schema_and_context(root: Path) -> list[dict]:
    findings: list[dict] = []
    db_py = root / "booking_app" / "db.py"
    schema_sql = root / "booking_app" / "schema.sql"
    ctx_path = root / "project-context.md"
    readme_path = root / "README.md"

    db_text = _read(db_py)
    schema_text = _read(schema_sql)
    ctx_text = _read(ctx_path)
    readme_text = _read(readme_path)

    m_ver = re.search(r"SCHEMA_VERSION\s*=\s*(\d+)", db_text)
    schema_version = int(m_ver.group(1)) if m_ver else None
    minute_precision = "start_at % 60 = 0" in schema_text

    if schema_version is None:
        findings.append({
            "check": "schema_sync",
            "severity": "error",
            "file": "booking_app/db.py",
            "message": "无法解析 SCHEMA_VERSION 常量。",
        })
        return findings

    if f"v{schema_version}" not in readme_text:
        findings.append({
            "check": "schema_sync",
            "severity": "error",
            "file": "README.md",
            "message": f"README.md 未同步当前数据库 schema 版本 v{schema_version}。",
        })

    if f"v{schema_version}" not in ctx_text and f"schema {schema_version}" not in ctx_text.lower():
        findings.append({
            "check": "schema_sync",
            "severity": "error",
            "file": "project-context.md",
            "message": f"project-context.md 未注明当前 schema v{schema_version}。",
        })

    if minute_precision:
        stale_patterns = [
            ("每1800秒一槽", "仍将预约冲突机制描述为 1800 秒固定槽，未同步 v7 精确半开区间判重"),
            ("半点同日30分钟至4h", "仍将预约粒度写死为半点，未同步 D-025 任意整分钟规则"),
        ]
        for token, desc in stale_patterns:
            if token in ctx_text:
                findings.append({
                    "check": "schema_sync",
                    "severity": "error",
                    "file": "project-context.md",
                    "message": f"project-context.md 规则滞后（命中 `{token}`）：{desc}。",
                })
        for pattern, label in [
            (r"08:00", "开放时间 08:00—22:00"),
            (r"3\s*人", "最少人数 3 人"),
            (r"任意", "任意整分钟预约"),
        ]:
            if not re.search(pattern, ctx_text):
                findings.append({
                    "check": "schema_sync",
                    "severity": "error",
                    "file": "project-context.md",
                    "message": f"project-context.md 缺少当前代码已生效的业务约束：{label}。",
                })
    return findings


def check_decision_log(root: Path) -> list[dict]:
    findings: list[dict] = []
    path = root / "decision-log.md"
    text = _read(path)
    entries = re.findall(r"^##\s+(D-\d{3})\b(.*)$", text, re.M)
    actual_count = len(entries)

    header_block = "\n".join(text.splitlines()[:10])
    m_claimed = re.search(r"当前\s*(\d+)\s*条记录", header_block)
    if m_claimed and int(m_claimed.group(1)) != actual_count:
        findings.append({
            "check": "decision_log",
            "severity": "error",
            "file": "decision-log.md",
            "message": f"顶部导语宣称 {m_claimed.group(1)} 条记录，但正文实际有 {actual_count} 条（D-001 至 {entries[-1][0]}）。",
        })

    pending_headings = [did for did, rest in entries if "待实现" in rest or "待验证" in rest]
    if pending_headings:
        findings.append({
            "check": "decision_log",
            "severity": "error",
            "file": "decision-log.md",
            "message": f"仍有 {len(pending_headings)} 条已交付决策的标题残留“待实现/待验证”标记：{', '.join(pending_headings)}。",
        })
    return findings


def check_retrospective(root: Path) -> list[dict]:
    findings: list[dict] = []
    path = root / "retrospective.md"
    text = _read(path)

    if "尚待实施" in text:
        findings.append({
            "check": "retrospective",
            "severity": "error",
            "file": "retrospective.md",
            "message": "retrospective.md 正文仍包含过时表述“尚待实施”，与 Epic 4 及 v7 已完成交付矛盾。",
        })

    required_topics = [
        (["完整方案设计", "规划深度"], "缺少讲义第 12 页要求的 BMAD 三档规划深度选择与理由"),
        (["反转", "故事数", "变更频率"], "缺少讲义第 29 页要求回答的“规划净收益在什么条件下反转”（故事数/人数/熟悉度/变更频率）"),
        (["规则13", "规则 13"], "未具体回答讲义第 29 页“哪几条 project-context 规则真正拦住过智能体”的实证记录"),
        (["Brooks", "No Silver Bullet"], "建议补充讲义第 40 页推荐引用的 Brooks (1986) 文献对照"),
        (["Scrum Guide"], "建议补充讲义第 40 页推荐引用的 Scrum Guide 文献对照"),
        (["Nygard"], "建议补充讲义第 40 页推荐引用的 Nygard (2011) ADR 文献对照"),
        (["bmad-doc-sync-audit", "bmb"], "未记录自定义工作流（bmb 加分项）的动机与实测效果"),
    ]
    for keywords, msg in required_topics:
        if not any(kw in text for kw in keywords):
            findings.append({
                "check": "retrospective",
                "severity": "error",
                "file": "retrospective.md",
                "message": msg + "。",
            })
    return findings


def check_traceability(root: Path) -> list[dict]:
    findings: list[dict] = []
    path = root / "docs" / "traceability.md"
    text = _read(path)
    if "D-024" not in text or "D-025" not in text:
        findings.append({
            "check": "traceability",
            "severity": "error",
            "file": "docs/traceability.md",
            "message": "docs/traceability.md 未补充 2026-11-17 网站试用反馈改动（D-024/D-025，schema v7）的追踪映射。",
        })
    if "minute-precision/performance-result.json" not in text and "feedback-2026-11-17.md" not in text:
        findings.append({
            "check": "traceability",
            "severity": "error",
            "file": "docs/traceability.md",
            "message": "docs/traceability.md 中的 NFR-03 追踪入口未指向最新 v7 性能证据。",
        })
    return findings


def check_sprint_and_epic4(root: Path) -> list[dict]:
    findings: list[dict] = []
    sprint_path = root / "_bmad-output" / "implementation-artifacts" / "sprint-status.yaml"
    sprint_text = _read(sprint_path)
    if re.search(r"^\s*status:\s*open\s*$", sprint_text, re.M):
        findings.append({
            "check": "sprint_status",
            "severity": "error",
            "file": "_bmad-output/implementation-artifacts/sprint-status.yaml",
            "message": "sprint-status.yaml 中存在已收口史诗仍处于 status: open 的行动项。",
        })

    epic4_events = root / "docs" / "evidence" / "epic-4-work-events.jsonl"
    if epic4_events.is_file():
        events_text = _read(epic4_events)
        for story_id in (
            "4-1-supervisor-identity",
            "4-2-supervised-booking",
            "4-3-supervised-cancellation",
            "4-4-weekly-applications",
            "4-5-batch-maintenance",
        ):
            if story_id not in events_text:
                findings.append({
                    "check": "sprint_status",
                    "severity": "error",
                    "file": "docs/evidence/epic-4-work-events.jsonl",
                    "message": f"epic-4-work-events.jsonl 缺少故事 {story_id} 的验收事件记录。",
                })
    return findings


def check_markdown_links(root: Path) -> list[dict]:
    findings: list[dict] = []
    skip_dirs = {".git", ".venv", ".tools", "work", "_bmad", ".agents", "__pycache__"}
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        parts = set(path.relative_to(root).parts)
        if parts & skip_dirs:
            continue
        if rel.startswith("docs/evidence/reviews/"):
            continue
        text = _read(path)
        for match in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", text):
            raw = match.group(1).strip()
            target_str = raw.split("#", 1)[0].strip()
            if not target_str or target_str.startswith(("http://", "https://", "mailto:", "file:")):
                continue
            target = (path.parent / target_str).resolve()
            if not target.exists():
                findings.append({
                    "check": "markdown_links",
                    "severity": "error",
                    "file": rel,
                    "message": f"相对链接失效：`{raw}`。",
                })
    return findings


def check_portable_paths(root: Path) -> list[dict]:
    findings: list[dict] = []
    targets: list[Path] = [
        root / "README.md",
        root / "decision-log.md",
        root / "retrospective.md",
        root / "project-context.md",
    ]
    for folder in (root / "_bmad-output", root / "docs"):
        if folder.is_dir():
            for path in sorted(folder.rglob("*.md")):
                rel = path.relative_to(root).as_posix()
                if rel.startswith(("docs/evidence/", "docs/experiments/")):
                    continue
                targets.append(path)

    abs_pattern = re.compile(r"(?:/Users/[A-Za-z0-9._-]+/|/home/[A-Za-z0-9._-]+/)")
    for path in targets:
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        text = _read(path)
        matches = abs_pattern.findall(text)
        if matches:
            findings.append({
                "check": "portable_paths",
                "severity": "error",
                "file": rel,
                "message": f"包含 {len(matches)} 处不可移植的本机绝对路径（例如 `{matches[0]}...`）。",
            })
    return findings


def run_audit(root: Path) -> dict:
    root = root.resolve()
    findings: list[dict] = []
    findings.extend(check_schema_and_context(root))
    findings.extend(check_decision_log(root))
    findings.extend(check_retrospective(root))
    findings.extend(check_traceability(root))
    findings.extend(check_sprint_and_epic4(root))
    findings.extend(check_markdown_links(root))
    findings.extend(check_portable_paths(root))

    errors = sum(1 for item in findings if item["severity"] == "error")
    warnings = sum(1 for item in findings if item["severity"] == "warning")
    by_check: dict[str, int] = {}
    for item in findings:
        by_check[item["check"]] = by_check.get(item["check"], 0) + 1

    return {
        "workflow": "bmad-doc-sync-audit",
        "audited_at_utc": datetime.now(timezone.utc).isoformat(),
        "gate": "PASS" if errors == 0 else "FAIL",
        "summary": {
            "total_findings": len(findings),
            "errors": errors,
            "warnings": warnings,
            "by_check": by_check,
        },
        "findings": findings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="BMAD 文档与代码同步审计工具")
    parser.add_argument("--project-root", type=Path, default=Path("."), help="项目仓库根目录")
    parser.add_argument("--output", type=Path, help="可选：将 JSON 审计结果写入文件")
    parser.add_argument("--json", action="store_true", help="向标准输出打印完整 JSON")
    args = parser.parse_args(argv)

    report = run_audit(args.project_root)
    payload = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")

    if args.json:
        print(payload, end="")
    else:
        print(
            f"[bmad-doc-sync-audit] gate={report['gate']} "
            f"errors={report['summary']['errors']} warnings={report['summary']['warnings']}"
        )
        for item in report["findings"]:
            print(f"- [{item['severity'].upper()}] ({item['check']}) {item['file']}: {item['message']}")
    return 0 if report["gate"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

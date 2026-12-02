"""Repository CLI entrypoint for the custom BMAD workflow skill `bmad-doc-sync-audit`."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_SKILL_SCRIPT = (
    Path(__file__).resolve().parent.parent
    / ".agents"
    / "skills"
    / "bmad-doc-sync-audit"
    / "scripts"
    / "audit_doc_sync.py"
)
_SPEC = spec_from_file_location("bmad_doc_sync_audit_impl", _SKILL_SCRIPT)
assert _SPEC and _SPEC.loader
_MODULE = module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)

run_audit = _MODULE.run_audit
main = _MODULE.main

if __name__ == "__main__":
    raise SystemExit(main())

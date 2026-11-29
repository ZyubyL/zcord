#!/usr/bin/env python3
from __future__ import annotations

import ast
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
API_ROOT = REPO_ROOT / "src" / "zcord" / "api"

ALLOWED_ROOTS = {
    "Model",
    "Enum",
    "IntEnum",
    "StrEnum",
    "IntFlag",
}

# Intentional escape hatches: (repo-relative path, class name)
ALLOWLIST: set[tuple[str, str]] = {
    ("src/zcord/api/model.py", "Model"),
    ("src/zcord/api/model.py", "_FieldSpec"),
}


def _base_name(node: ast.expr) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def _iter_class_defs() -> list[tuple[Path, ast.ClassDef]]:
    defs: list[tuple[Path, ast.ClassDef]] = []
    for path in sorted(API_ROOT.rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        defs.extend(
            (path, node) for node in tree.body if isinstance(node, ast.ClassDef)
        )
    return defs


def main() -> int:
    if not API_ROOT.exists():
        print(f"API root not found: {API_ROOT}", file=sys.stderr)
        return 2

    class_defs = _iter_class_defs()
    by_name: dict[str, list[tuple[Path, ast.ClassDef]]] = {}
    for path, node in class_defs:
        by_name.setdefault(node.name, []).append((path, node))

    cache: dict[str, bool] = {}

    def is_allowed(name: str, stack: set[str] | None = None) -> bool:
        if name in ALLOWED_ROOTS:
            return True
        if name in cache:
            return cache[name]

        stack = stack or set()
        if name in stack:
            cache[name] = False
            return False
        stack.add(name)

        ok = False
        for _, node in by_name.get(name, []):
            base_names = [
                b for b in (_base_name(base) for base in node.bases) if b
            ]
            if base_names and all(
                is_allowed(b, stack.copy()) for b in base_names
            ):
                ok = True
                break

        cache[name] = ok
        return ok

    errors: list[str] = []

    for path, node in class_defs:
        rel = path.relative_to(REPO_ROOT).as_posix()
        if (rel, node.name) in ALLOWLIST:
            continue

        if not node.bases:
            errors.append(f"{rel}:{node.lineno} {node.name} has no base class")
            continue

        bad: list[str] = []
        for base in node.bases:
            name = _base_name(base)
            if name is None:
                bad.append(ast.unparse(base))
            elif not is_allowed(name):
                bad.append(name)

        if bad:
            bases = ", ".join(ast.unparse(base) for base in node.bases)
            errors.append(
                f"{rel}:{node.lineno} {node.name}({bases}) "
                f"has disallowed base(s): {', '.join(bad)}"
            )

    if errors:
        print("Invalid API class bases:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        print(
            "\nAllowed roots: " + ", ".join(sorted(ALLOWED_ROOTS)),
            file=sys.stderr,
        )
        return 1

    print(f"OK: {len(class_defs)} API classes checked in {API_ROOT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

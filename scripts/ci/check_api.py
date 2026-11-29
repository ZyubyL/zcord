#!/usr/bin/env python3
from __future__ import annotations

import ast
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Callable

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
BASE_ALLOWLIST: set[tuple[str, str]] = {
    ("src/zcord/api/model.py", "Model"),
    ("src/zcord/api/model.py", "_FieldSpec"),
}
DATACLASS_ALLOWLIST: set[tuple[str, str]] = set()


@dataclass(frozen=True, slots=True)
class ClassDefInfo:
    path: Path
    rel: str
    node: ast.ClassDef


def base_name(node: ast.expr) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def iter_class_defs(root: Path) -> list[ClassDefInfo]:
    defs: list[ClassDefInfo] = []
    for path in sorted(root.rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        rel = path.relative_to(REPO_ROOT).as_posix()
        defs.extend(
            ClassDefInfo(path, rel, node)
            for node in tree.body
            if isinstance(node, ast.ClassDef)
        )
    return defs


def make_resolver(
    defs: list[ClassDefInfo], allowed_roots: set[str]
) -> Callable[[str], bool]:
    by_name: dict[str, list[ClassDefInfo]] = {}
    for info in defs:
        by_name.setdefault(info.node.name, []).append(info)

    cache: dict[str, bool] = {}

    def resolves(name: str, stack: set[str] | None = None) -> bool:
        if name in allowed_roots:
            return True
        if name in cache:
            return cache[name]

        stack = stack or set()
        if name in stack:
            cache[name] = False
            return False
        stack.add(name)

        ok = False
        for info in by_name.get(name, []):
            names = [
                b for b in (base_name(base) for base in info.node.bases) if b
            ]
            if names and all(resolves(b, stack.copy()) for b in names):
                ok = True
                break

        cache[name] = ok
        return ok

    def resolve(name: str) -> bool:
        return resolves(name)

    return resolve


def dataclass_options(node: ast.ClassDef) -> dict[str, bool] | None:
    for dec in node.decorator_list:
        func = dec.func if isinstance(dec, ast.Call) else dec
        dec_name = base_name(func)
        if dec_name != "dataclass":
            continue
        if not isinstance(dec, ast.Call):
            return {}

        options: dict[str, bool] = {}
        pos_names = [
            "init",
            "repr",
            "eq",
            "order",
            "unsafe_hash",
            "frozen",
            "match_args",
            "kw_only",
            "slots",
            "weakref_slot",
        ]
        for i, arg in enumerate(dec.args):
            if (
                i < len(pos_names)
                and pos_names[i] in {"frozen", "slots"}
                and isinstance(arg, ast.Constant)
                and isinstance(arg.value, bool)
            ):
                options[pos_names[i]] = arg.value

        for kw in dec.keywords:
            if (
                kw.arg in {"frozen", "slots"}
                and isinstance(kw.value, ast.Constant)
                and isinstance(kw.value.value, bool)
            ):
                options[kw.arg] = kw.value.value
        return options
    return None


def check_bases(
    defs: list[ClassDefInfo], resolves: Callable[[str], bool]
) -> list[str]:
    errors: list[str] = []
    for info in defs:
        if (info.rel, info.node.name) in BASE_ALLOWLIST:
            continue

        if not info.node.bases:
            errors.append(
                f"{info.rel}:{info.node.lineno} {info.node.name} "
                "has no base class"
            )
            continue

        bad: list[str] = []
        for base in info.node.bases:
            name = base_name(base)
            if name is None or not resolves(name):
                bad.append(ast.unparse(base))

        if bad:
            bases = ", ".join(ast.unparse(base) for base in info.node.bases)
            errors.append(
                f"{info.rel}:{info.node.lineno} {info.node.name}({bases}) "
                f"has disallowed base(s): {', '.join(bad)}"
            )
    return errors


def check_model_dataclasses(
    defs: list[ClassDefInfo], resolves_model: Callable[[str], bool]
) -> tuple[list[str], int]:
    errors: list[str] = []
    checked = 0

    for info in defs:
        if info.path.name != "models.py":
            continue
        if (info.rel, info.node.name) in DATACLASS_ALLOWLIST:
            continue

        base_names = [
            b for b in (base_name(base) for base in info.node.bases) if b
        ]
        if not any(resolves_model(b) for b in base_names):
            continue

        checked += 1
        options = dataclass_options(info.node)
        if options is None:
            errors.append(
                f"{info.rel}:{info.node.lineno} {info.node.name} "
                "is missing @dataclass decorator"
            )
            continue

        missing = [
            name
            for name in ("frozen", "slots")
            if options.get(name) is not True
        ]
        if missing:
            errors.append(
                f"{info.rel}:{info.node.lineno} {info.node.name} "
                "@dataclass must have "
                + ", ".join(f"{name}=True" for name in missing)
            )

    return errors, checked


def main() -> int:
    if not API_ROOT.exists():
        print(f"API root not found: {API_ROOT}", file=sys.stderr)
        return 2

    defs = iter_class_defs(API_ROOT)
    resolves_allowed = make_resolver(defs, ALLOWED_ROOTS)
    resolves_model = make_resolver(defs, {"Model"})

    base_errors = check_bases(defs, resolves_allowed)
    dataclass_errors, checked_models = check_model_dataclasses(
        defs, resolves_model
    )

    if base_errors or dataclass_errors:
        if base_errors:
            print("Invalid API class bases:", file=sys.stderr)
            for err in base_errors:
                print(f"  - {err}", file=sys.stderr)
        if dataclass_errors:
            print("Invalid model dataclasses:", file=sys.stderr)
            for err in dataclass_errors:
                print(f"  - {err}", file=sys.stderr)
        print(
            "\nAllowed base roots: " + ", ".join(sorted(ALLOWED_ROOTS)),
            file=sys.stderr,
        )
        return 1

    print(
        f"OK: {len(defs)} API classes checked; "
        f"{checked_models} model dataclasses verified"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

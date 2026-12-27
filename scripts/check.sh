#!/usr/bin/env sh

for cmd in "ruff check" "ty check" "pyrefly check" mypy basedpyright; do
    name="${cmd%% *}"
    echo "::group::$name"
    uv run $cmd src/zcord
    echo "::endgroup::"
done

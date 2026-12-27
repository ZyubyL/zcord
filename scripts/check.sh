#!/usr/bin/env sh

failed=0

for cmd in "ruff check" "ty check" "pyrefly check" mypy basedpyright; do
    name="${cmd%% *}"
    echo "::group::$name"
    if ! uv run $cmd src/zcord; then
        failed=1
    fi
    echo "::endgroup::"
done

exit "$failed"

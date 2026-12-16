import sys

if sys.version_info >= (3, 15):
    from builtins import sentinel
else:
    # basedpyright flag lowercase sentinel as unknown
    from typing_extensions import Sentinel as sentinel  # noqa: N813

MISSING = sentinel("MISSING")
"""A special marker to distinguish an explicit "not provided" \
value from [`None`][]."""

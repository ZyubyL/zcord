import sys

if sys.version_info >= (3, 15):
    from builtins import sentinel
else:
    from typing_extensions import sentinel

MISSING = sentinel("MISSING")
"""A special marker to distinguish an explicit "not provided" \
value from [`None`][]."""

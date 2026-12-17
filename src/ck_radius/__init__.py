"""ck_radius -- the breakdown radius of a covariate adjustment set.

Observational causal discovery returns an equivalence class (a CPDAG). An
analyst orients the remaining edges with background knowledge, Meek's rules
propagate it, and an adjustment set ``Z`` is read off the resulting MPDAG
``G0``. The breakdown radius ``r_val`` is the fewest orientation claims of
``G0`` that, if wrong, can make ``Z`` an invalid adjustment set. It is computed
from the analyst's own inputs only, never from the true graph.

Quickstart::

    from ck_radius import MPDAG, breakdown_radius, describe

    cpdag = MPDAG(nodes="CXY", undirected=[("C", "X"), ("C", "Y"), ("X", "Y")])
    result = breakdown_radius(cpdag, [("C", "X"), ("X", "Y")],
                              x="X", y="Y", z=frozenset({"C"}))
    result.radius   # 1

``result.radius`` is :data:`UNREACHED` (``-1``) when no reachable knowledge
state invalidates ``Z``: a status, not a number.

Main entry points (imported lazily, so ``import ck_radius`` stays light):

``breakdown_radius``, ``describe``, ``HybridResult``
    from :mod:`ck_radius.hybrid`.
``MPDAG``
    from :mod:`ck_radius.demo.graph`.
``UNREACHED``
    from :mod:`ck_radius.core.conventions`.
"""

from __future__ import annotations

import importlib
from typing import Any

__version__ = "0.1.0"

_LAZY = {
    "breakdown_radius": "ck_radius.hybrid",
    "describe": "ck_radius.hybrid",
    "HybridResult": "ck_radius.hybrid",
    "MPDAG": "ck_radius.demo.graph",
    "UNREACHED": "ck_radius.core.conventions",
}

__all__ = ["__version__", *_LAZY]


def __getattr__(name: str) -> Any:
    if name in _LAZY:
        value = getattr(importlib.import_module(_LAZY[name]), name)
        globals()[name] = value
        return value
    raise AttributeError(f"module 'ck_radius' has no attribute {name!r}")

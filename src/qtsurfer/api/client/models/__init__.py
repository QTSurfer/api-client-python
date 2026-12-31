"""Re-export of every generated model plus public compatibility types.

All request/response dataclasses live in
``qtsurfer.api.client._generated.models``; importing this module makes
them available at the shorter ``qtsurfer.api.client.models`` path.
"""

from enum import StrEnum
from typing import TypeAlias

from qtsurfer.api.client._generated.models import *  # noqa: F401,F403
from qtsurfer.api.client._generated.models import InstrumentListResponse, PoolListResponse
from qtsurfer.api.client._generated.models import __all__ as _generated_all

# The generator flattens named oneOf unions. Keep the spec names available
# to consumers at the public facade.
ScalarStrategyParamValue: TypeAlias = bool | float | str
InstrumentCatalogueResponse: TypeAlias = InstrumentListResponse | PoolListResponse


class GetSweepGroupResultRank(StrEnum):
    """Legacy names for a single sweep-group ranking metric.

    The rank parameter also accepts comma-separated metric names in a string.
    """

    PROFITRATIO = "profitRatio"
    TOTAL = "total"
    WINRATE = "winRate"


__all__ = (
    *_generated_all,
    "GetSweepGroupResultRank",
    "ScalarStrategyParamValue",
    "InstrumentCatalogueResponse",
)

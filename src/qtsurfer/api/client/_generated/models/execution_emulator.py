from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_emulator_params import ExecutionEmulatorParams


T = TypeVar("T", bound="ExecutionEmulator")


@_attrs_define
class ExecutionEmulator:
    """How the orders of a backtest are filled. Omit it to keep the default execution: a fill at
    the signal price with the fee rates of `baseConfig`. Accepted by `execute`, by `executeSweep`
    (walk-forward included) and by the `paper` block of a live run.

    - `classic`: the default execution with a choice of fee model and slippage.
    - `amm`: orders are priced against a DEX pool, so their size moves the price they get. The
      pool's own fees apply and are charged in the quote asset: leave `feeRate`, `buyFeeRate`,
      `sellFeeRate` and `feeLeg` out (`feeRate` at its default and `feeLeg` as `RECEIVED` or
      `QUOTE` are accepted and have no effect; any `buyFeeRate` or `sellFeeRate`, any other
      `feeRate` and `feeLeg: BASE` are `400`).
    - `auto`: picks one from the kind of venue. `venue: cex` is `classic`; `venue: dex` with a
      `protocol` is `amm` for that pool, and the rules of `amm` apply.

    An unknown kind, an unknown parameter or a value out of range is `400` naming it, before
    anything runs. Amounts in `amm` parameters are in the quote asset (SOL) and whole tokens.
    See the sweep guide for every parameter and its default.

        Attributes:
            kind (str): `classic`, `amm` or `auto`. Example: amm.
            params (ExecutionEmulatorParams | Unset): The parameters of that kind. Omitted ones take their defaults.
                Example: {'pool': 'pumpCurve', 'maxSlippagePct': 3}.
    """

    kind: str
    params: ExecutionEmulatorParams | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )
        if params is not UNSET:
            field_dict["params"] = params

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_emulator_params import ExecutionEmulatorParams

        d = dict(src_dict)
        kind = d.pop("kind")

        _params = d.pop("params", UNSET)
        params: ExecutionEmulatorParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = ExecutionEmulatorParams.from_dict(_params)

        execution_emulator = cls(
            kind=kind,
            params=params,
        )

        return execution_emulator

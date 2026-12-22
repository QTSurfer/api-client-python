from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attach_context import AttachContext
    from ..models.equity_curve_options import EquityCurveOptions
    from ..models.execute_backtest_body_params import ExecuteBacktestBodyParams
    from ..models.sweep_base_config import SweepBaseConfig


T = TypeVar("T", bound="ExecuteBacktestBody")


@_attrs_define
class ExecuteBacktestBody:
    """
    Attributes:
        prepare_job_id (str): Job ID returned by `POST /prepare` (must be in `Completed` state) Example:
            13RBLGQlPnfDjO6wyKSX8i.
        strategy_id (str): Unique identifier for a compiled strategy, derived from the source itself: the same code
            always yields the same id, for every caller. How much formatting the id ignores depends on
            the language — see `POST /strategy` for exactly which rewrites preserve it and which do
            not.
             Example: 6bsh31ikwkuivhtgcoa6s4.
        store_signals (bool | Unset): When true, the emitted signals are stored and the
            response includes `signalsUrl` / `signalsId` fields. Defaults to false.
             Default: False.
        equity_curve (EquityCurveOptions | Unset): Requested equity-curve transform, applied server-side in a fixed
            pipeline order: `resample` (point count) then `differential` (encoding) then `outMode` (JSON shape) — each stage
            assumes the previous one already ran. A server-side size guard can still force a smaller/deflated shape above
            its thresholds regardless of what is requested here — see `EquityCurveMeta` for what actually happened.
        base_config (SweepBaseConfig | Unset):
        params (ExecuteBacktestBodyParams | Unset): Strategy properties to apply to this run. Omit to run the strategy's
            declared
            defaults, which is exactly what a request without this field has always done.

            Each key is the `name` declared on the strategy's `@StrategyProperty`, which
            need NOT match the Java field it annotates — `GET`/`POST /strategy` returns
            `declaredProperties` for precisely this. A key naming no declared property is
            rejected: the job fails with the list of names the strategy does declare,
            rather than completing at the defaults and handing back a plausible result for
            parameters nobody chose.

            Scalars only — number, string or boolean. Ranges and lists belong to
            `executeSweep`; one request here is one run. `null` is not a value: leave the
            key out to keep a property at its default. Keys are made of letters, digits,
            `_`, `-` and dots, and may not be `strategyId`, `storeSignals`, `equityCurve`,
            `backtestEnabled` or `backtestFakeExecution` — those configure the job rather
            than the strategy.
             Example: {'ema.fast.period': 9, 'ema.slow.period': 21, 'risk.pct': 0.5}.
        offset (str | Unset): Attach the strategy late, as live attaches it when a notice arrives: when the notice
            arrives. Either a duration after the first data point of the prepared range, or an ISO-8601
            date-time.

            The strategy sees nothing before the first data point at or after
            `first data point + offset + attachDelay` (or `offset + attachDelay` for a date-time), and
            its `onAttach` runs on that point, with its time as the clock. A bar is delivered whole: the
            first bar is the first one that opens at or after that instant.

            A duration is numbers each followed by a unit (`d`, `h`, `m`, `s`, `ms`), the units from
            largest to smallest and each at most once, with no spaces: `500ms`, `1000s`, `90m`, `1h30m`,
            `2d`; at most `30d`. A date-time with no zone is UTC; a date without a time is not taken.

            A date-time is checked against the data the prepare covers, a dataset's own span included:
            one before the data starts is `400`. A late attach that falls after the data ends is `400`
            when the range shows it, and otherwise a failed run saying where the attach fell and where
            the data ended.

            Omit it, or send `0s`, to attach on the first data point. Two spellings of one value
            (`90m`, `1h30m`) are the same request.
        attach_delay (str | Unset): The time from the notice (`offset`) to the first data point the strategy sees: live,
            what
            it takes to attach a strategy after a notice. A duration as `offset` takes one: `0s`,
            `500ms`, `2s`, `1m30s`. Adds to `offset`.
        attach_context (AttachContext | Unset): Data the strategy reads in `onAttach`, as it reads the `data` of a
            notice in a live run: a
            flat map from a key to a text, a number or a boolean. The strategy always reads text, and
            the result returns text (`AttachContextText`). In a backtest or a sweep the strategy gets it from the request,
            through the same accessors as live: `getData`, `hasData`, `getDataCount` and `getDataKey`
            of the `StrategyContext` it is given in Java, and `$context` in QTScript. Without it they
            answer `""`, `false` and `0`, as they did before this field existed.

            Up to 32 entries. Each key starts with a letter and is made of letters of either case,
            digits and `_`, with parts separated by `.` (`risk.score`, `delaySec`), up to 64
            characters. A key keeps the case it was sent in, and the strategy finds it by that exact
            text; two keys that differ only in case (`delaySec` and `delaysec`) are `400`. Each value
            is a `NoticeDataValue`. Anything else is `400`, and the message says which limit it broke.
            They are the limits of a notice's `data`.

            `{}` and `null` are the same as leaving the field out: no change to the job or sweep, and
            nothing echoed. The other fields of the strategy's context (`getId`, `getExchange`,
            `getSegment`, the instrument) are what a backtest gives it today; this field adds to them
            and replaces none.
    """

    prepare_job_id: str
    strategy_id: str
    store_signals: bool | Unset = False
    equity_curve: EquityCurveOptions | Unset = UNSET
    base_config: SweepBaseConfig | Unset = UNSET
    params: ExecuteBacktestBodyParams | Unset = UNSET
    offset: str | Unset = UNSET
    attach_delay: str | Unset = UNSET
    attach_context: AttachContext | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        prepare_job_id = self.prepare_job_id

        strategy_id = self.strategy_id

        store_signals = self.store_signals

        equity_curve: dict[str, Any] | Unset = UNSET
        if not isinstance(self.equity_curve, Unset):
            equity_curve = self.equity_curve.to_dict()

        base_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.base_config, Unset):
            base_config = self.base_config.to_dict()

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        offset = self.offset

        attach_delay = self.attach_delay

        attach_context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attach_context, Unset):
            attach_context = self.attach_context.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "prepareJobId": prepare_job_id,
                "strategyId": strategy_id,
            }
        )
        if store_signals is not UNSET:
            field_dict["storeSignals"] = store_signals
        if equity_curve is not UNSET:
            field_dict["equityCurve"] = equity_curve
        if base_config is not UNSET:
            field_dict["baseConfig"] = base_config
        if params is not UNSET:
            field_dict["params"] = params
        if offset is not UNSET:
            field_dict["offset"] = offset
        if attach_delay is not UNSET:
            field_dict["attachDelay"] = attach_delay
        if attach_context is not UNSET:
            field_dict["attachContext"] = attach_context

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attach_context import AttachContext
        from ..models.equity_curve_options import EquityCurveOptions
        from ..models.execute_backtest_body_params import ExecuteBacktestBodyParams
        from ..models.sweep_base_config import SweepBaseConfig

        d = dict(src_dict)
        prepare_job_id = d.pop("prepareJobId")

        strategy_id = d.pop("strategyId")

        store_signals = d.pop("storeSignals", UNSET)

        _equity_curve = d.pop("equityCurve", UNSET)
        equity_curve: EquityCurveOptions | Unset
        if isinstance(_equity_curve, Unset):
            equity_curve = UNSET
        else:
            equity_curve = EquityCurveOptions.from_dict(_equity_curve)

        _base_config = d.pop("baseConfig", UNSET)
        base_config: SweepBaseConfig | Unset
        if isinstance(_base_config, Unset):
            base_config = UNSET
        else:
            base_config = SweepBaseConfig.from_dict(_base_config)

        _params = d.pop("params", UNSET)
        params: ExecuteBacktestBodyParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = ExecuteBacktestBodyParams.from_dict(_params)

        offset = d.pop("offset", UNSET)

        attach_delay = d.pop("attachDelay", UNSET)

        _attach_context = d.pop("attachContext", UNSET)
        attach_context: AttachContext | Unset
        if isinstance(_attach_context, Unset):
            attach_context = UNSET
        else:
            attach_context = AttachContext.from_dict(_attach_context)

        execute_backtest_body = cls(
            prepare_job_id=prepare_job_id,
            strategy_id=strategy_id,
            store_signals=store_signals,
            equity_curve=equity_curve,
            base_config=base_config,
            params=params,
            offset=offset,
            attach_delay=attach_delay,
            attach_context=attach_context,
        )

        execute_backtest_body.additional_properties = d
        return execute_backtest_body

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

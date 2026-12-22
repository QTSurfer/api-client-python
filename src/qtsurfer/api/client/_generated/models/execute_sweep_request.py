from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attach_context import AttachContext
    from ..models.equity_curve_request import EquityCurveRequest
    from ..models.sweep_base_config import SweepBaseConfig
    from ..models.sweep_spec_request import SweepSpecRequest
    from ..models.walk_forward_request import WalkForwardRequest


T = TypeVar("T", bound="ExecuteSweepRequest")


@_attrs_define
class ExecuteSweepRequest:
    """
    Attributes:
        strategy_id (str): Unique identifier for a compiled strategy, derived from the source itself: the same code
            always yields the same id, for every caller. How much formatting the id ignores depends on
            the language — see `POST /strategy` for exactly which rewrites preserve it and which do
            not.
             Example: 6bsh31ikwkuivhtgcoa6s4.
        sweep (SweepSpecRequest):  Example: {'sampler': 'lhs', 'seed': 487221, 'samples': 100, 'objective': 'sharpe',
            'params': {'rsiPeriod': {'from': 7, 'to': 28, 'step': 1}, 'useTrendFilter': {'values': [True, False]}}}.
        base_config (SweepBaseConfig | Unset):
        store_signals (bool | Unset): Has no effect today: a sweep keeps no signals of its runs, whatever is sent, and
            no answer of
            a sweep links to any. To read the signals of one run, send its `params` to `execute` with
            `storeSignals: true`.
             Default: False.
        shards (int | Unset): Requested horizontal shard count; 0 or omitted selects automatically. Default: 0.
        min_trade_floor (int | Unset): Trials below this trade count are flagged but remain in the results. Default: 30.
        walk_forward (WalkForwardRequest | Unset): Opt in to walk-forward validation. Present, the sweep runs as F
            sequential folds and the result gains a `walkForward` section; absent, nothing about the sweep changes. Two
            requests that differ only in this block are two different sweeps and do not deduplicate against each other.
        equity_curve (EquityCurveRequest | Unset): Selection (`mode`/`n`/`maxPct`) plus the transform preference
            (`resample`/`differential`/`outMode`) applied by `GET .../equityCurve` whenever ITS OWN query params are absent,
            for a curve this sweep retained. The transform half never affects retention or `sweepId` — a caller can always
            override it per-request at read time regardless of what was submitted here.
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
        offsets (list[str] | Unset): Run the grid at several late attaches in one sweep. Every parameter vector runs
            once at
            each offset, attached as `offset` would attach it, and the sweep ranks the vector by how
            it did at its worst offset.

            2 to 16 values, all durations or all ISO-8601 date-times: a list that mixes the two is
            `400`. It cannot be sent together with `offset`, nor with `walkForward`. `attachDelay`
            adds to every offset.

            The values are sorted by what they resolve to, and two spellings of one value (`90m`,
            `1h30m`) count once, so the same offsets in another order or spelling are the same
            request; fewer than two different values is `400`. The sweep answers with that sorted
            list, one spelling each.

            Every offset reads the same data. An offset that falls at or past the end of the data
            fails the sweep, saying which. The sweep makes the grid size times the number of offsets
            runs (`totalRuns`).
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

    strategy_id: str
    sweep: SweepSpecRequest
    base_config: SweepBaseConfig | Unset = UNSET
    store_signals: bool | Unset = False
    shards: int | Unset = 0
    min_trade_floor: int | Unset = 30
    walk_forward: WalkForwardRequest | Unset = UNSET
    equity_curve: EquityCurveRequest | Unset = UNSET
    offset: str | Unset = UNSET
    offsets: list[str] | Unset = UNSET
    attach_delay: str | Unset = UNSET
    attach_context: AttachContext | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        strategy_id = self.strategy_id

        sweep = self.sweep.to_dict()

        base_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.base_config, Unset):
            base_config = self.base_config.to_dict()

        store_signals = self.store_signals

        shards = self.shards

        min_trade_floor = self.min_trade_floor

        walk_forward: dict[str, Any] | Unset = UNSET
        if not isinstance(self.walk_forward, Unset):
            walk_forward = self.walk_forward.to_dict()

        equity_curve: dict[str, Any] | Unset = UNSET
        if not isinstance(self.equity_curve, Unset):
            equity_curve = self.equity_curve.to_dict()

        offset = self.offset

        offsets: list[str] | Unset = UNSET
        if not isinstance(self.offsets, Unset):
            offsets = self.offsets

        attach_delay = self.attach_delay

        attach_context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attach_context, Unset):
            attach_context = self.attach_context.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "strategyId": strategy_id,
                "sweep": sweep,
            }
        )
        if base_config is not UNSET:
            field_dict["baseConfig"] = base_config
        if store_signals is not UNSET:
            field_dict["storeSignals"] = store_signals
        if shards is not UNSET:
            field_dict["shards"] = shards
        if min_trade_floor is not UNSET:
            field_dict["minTradeFloor"] = min_trade_floor
        if walk_forward is not UNSET:
            field_dict["walkForward"] = walk_forward
        if equity_curve is not UNSET:
            field_dict["equityCurve"] = equity_curve
        if offset is not UNSET:
            field_dict["offset"] = offset
        if offsets is not UNSET:
            field_dict["offsets"] = offsets
        if attach_delay is not UNSET:
            field_dict["attachDelay"] = attach_delay
        if attach_context is not UNSET:
            field_dict["attachContext"] = attach_context

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attach_context import AttachContext
        from ..models.equity_curve_request import EquityCurveRequest
        from ..models.sweep_base_config import SweepBaseConfig
        from ..models.sweep_spec_request import SweepSpecRequest
        from ..models.walk_forward_request import WalkForwardRequest

        d = dict(src_dict)
        strategy_id = d.pop("strategyId")

        sweep = SweepSpecRequest.from_dict(d.pop("sweep"))

        _base_config = d.pop("baseConfig", UNSET)
        base_config: SweepBaseConfig | Unset
        if isinstance(_base_config, Unset):
            base_config = UNSET
        else:
            base_config = SweepBaseConfig.from_dict(_base_config)

        store_signals = d.pop("storeSignals", UNSET)

        shards = d.pop("shards", UNSET)

        min_trade_floor = d.pop("minTradeFloor", UNSET)

        _walk_forward = d.pop("walkForward", UNSET)
        walk_forward: WalkForwardRequest | Unset
        if isinstance(_walk_forward, Unset):
            walk_forward = UNSET
        else:
            walk_forward = WalkForwardRequest.from_dict(_walk_forward)

        _equity_curve = d.pop("equityCurve", UNSET)
        equity_curve: EquityCurveRequest | Unset
        if isinstance(_equity_curve, Unset):
            equity_curve = UNSET
        else:
            equity_curve = EquityCurveRequest.from_dict(_equity_curve)

        offset = d.pop("offset", UNSET)

        offsets = cast(list[str], d.pop("offsets", UNSET))

        attach_delay = d.pop("attachDelay", UNSET)

        _attach_context = d.pop("attachContext", UNSET)
        attach_context: AttachContext | Unset
        if isinstance(_attach_context, Unset):
            attach_context = UNSET
        else:
            attach_context = AttachContext.from_dict(_attach_context)

        execute_sweep_request = cls(
            strategy_id=strategy_id,
            sweep=sweep,
            base_config=base_config,
            store_signals=store_signals,
            shards=shards,
            min_trade_floor=min_trade_floor,
            walk_forward=walk_forward,
            equity_curve=equity_curve,
            offset=offset,
            offsets=offsets,
            attach_delay=attach_delay,
            attach_context=attach_context,
        )

        execute_sweep_request.additional_properties = d
        return execute_sweep_request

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

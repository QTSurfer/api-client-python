from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attach_context import AttachContext
    from ..models.walk_forward_accepted import WalkForwardAccepted


T = TypeVar("T", bound="ExecuteSweepAccepted")


@_attrs_define
class ExecuteSweepAccepted:
    """
    Attributes:
        sweep_id (str):  Example: swp_95e47a7f0966ce11.
        request_id (str):
        total_runs (int): `gridSize`, or `gridSize` times the number of `offsets` for a sweep submitted with them. On a
            `walkForward` sweep it stays the size of the grid, and `walkForward.totalRuns` is what the sweep costs.
        grid_size (int): The parameter vectors the grid expands to, one run each at every offset.
        shards (int):
        seed (int): Effective seed used to expand the sweep.
        queued (bool): False when an identical sweep already exists and was not enqueued again.
        walk_forward (WalkForwardAccepted | Unset): Echo of the accepted walk-forward configuration, present only when
            the submit carried one. `inSamplePct` is the resolved value, so a request that omitted it can see what it got.
        offset (str | Unset): The `offset` the sweep attaches at, in one spelling (`1h30m` for `90m`, a date-time in
            UTC). Present only when the submit carried a late attach with `offset`.
        offsets (list[str] | Unset): The `offsets` the sweep attaches at, sorted by what they resolve to, one spelling
            each (`1h30m` for `90m`, a date-time in UTC). Present only when the submit carried `offsets`.
        attach_delay (str | Unset): The `attachDelay` the sweep attaches at, present with `offset` or `offsets`.
        attach_context (AttachContext | Unset): Text the strategy reads in `onAttach`, as it reads the `data` of a
            notice in a live run: a
            flat map of text to text. In a backtest or a sweep the strategy gets it from the request,
            through the same accessors as live: `getData`, `hasData`, `getDataCount` and `getDataKey`
            of the `StrategyContext` it is given in Java, and `$context` in QTScript. Without it they
            answer `""`, `false` and `0`, as they did before this field existed.

            Up to 32 entries. Each key is lower case, starts with a letter and is made of letters,
            digits and `_`, with parts separated by `.` (`risk.score`), up to 64 characters. Each value
            is a string of 1 to 256 characters with no control characters, so a number is sent as text
            (`"72"`), and what it means is for the strategy to parse. Anything else is `400`, and the
            message says which limit it broke. They are the limits of a notice's `data`.

            `{}` and `null` are the same as leaving the field out: no change to the job or sweep, and
            nothing echoed. The other fields of the strategy's context (`getId`, `getExchange`,
            `getSegment`, the instrument) are what a backtest gives it today; this field adds to them
            and replaces none.
    """

    sweep_id: str
    request_id: str
    total_runs: int
    grid_size: int
    shards: int
    seed: int
    queued: bool
    walk_forward: WalkForwardAccepted | Unset = UNSET
    offset: str | Unset = UNSET
    offsets: list[str] | Unset = UNSET
    attach_delay: str | Unset = UNSET
    attach_context: AttachContext | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sweep_id = self.sweep_id

        request_id = self.request_id

        total_runs = self.total_runs

        grid_size = self.grid_size

        shards = self.shards

        seed = self.seed

        queued = self.queued

        walk_forward: dict[str, Any] | Unset = UNSET
        if not isinstance(self.walk_forward, Unset):
            walk_forward = self.walk_forward.to_dict()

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
                "sweepId": sweep_id,
                "requestId": request_id,
                "totalRuns": total_runs,
                "gridSize": grid_size,
                "shards": shards,
                "seed": seed,
                "queued": queued,
            }
        )
        if walk_forward is not UNSET:
            field_dict["walkForward"] = walk_forward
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
        from ..models.walk_forward_accepted import WalkForwardAccepted

        d = dict(src_dict)
        sweep_id = d.pop("sweepId")

        request_id = d.pop("requestId")

        total_runs = d.pop("totalRuns")

        grid_size = d.pop("gridSize")

        shards = d.pop("shards")

        seed = d.pop("seed")

        queued = d.pop("queued")

        _walk_forward = d.pop("walkForward", UNSET)
        walk_forward: WalkForwardAccepted | Unset
        if isinstance(_walk_forward, Unset):
            walk_forward = UNSET
        else:
            walk_forward = WalkForwardAccepted.from_dict(_walk_forward)

        offset = d.pop("offset", UNSET)

        offsets = cast(list[str], d.pop("offsets", UNSET))

        attach_delay = d.pop("attachDelay", UNSET)

        _attach_context = d.pop("attachContext", UNSET)
        attach_context: AttachContext | Unset
        if isinstance(_attach_context, Unset):
            attach_context = UNSET
        else:
            attach_context = AttachContext.from_dict(_attach_context)

        execute_sweep_accepted = cls(
            sweep_id=sweep_id,
            request_id=request_id,
            total_runs=total_runs,
            grid_size=grid_size,
            shards=shards,
            seed=seed,
            queued=queued,
            walk_forward=walk_forward,
            offset=offset,
            offsets=offsets,
            attach_delay=attach_delay,
            attach_context=attach_context,
        )

        execute_sweep_accepted.additional_properties = d
        return execute_sweep_accepted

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

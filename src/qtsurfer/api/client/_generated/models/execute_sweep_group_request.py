from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.equity_curve_request import EquityCurveRequest
    from ..models.sweep_base_config import SweepBaseConfig
    from ..models.sweep_spec_request import SweepSpecRequest


T = TypeVar("T", bound="ExecuteSweepGroupRequest")


@_attrs_define
class ExecuteSweepGroupRequest:
    """A sweep over several of your datasets. It takes the fields of a sweep that apply to every
    dataset (`strategyId`, `sweep`, `baseConfig`, `equityCurve`, `minTradeFloor`, `shards`,
    `offset` or `offsets`, `attachDelay`), and names the datasets in exactly one of two ways: `collectionId`,
    optionally with `excludeDatasetIds`, or `datasetIds`. Sending both `collectionId` and
    `datasetIds`, or neither, is `400`, and so is `excludeDatasetIds` without `collectionId`.

    `walkForward` and `attachContext` are not accepted by a group yet and are `400`. There is no range: each dataset
    runs over the whole span of its current version,
    which your plan's `maxRangeDays` must cover.

        Attributes:
            strategy_id (str): Unique identifier for a compiled strategy, derived from the source itself: the same code
                always yields the same id, for every caller. How much formatting the id ignores depends on
                the language — see `POST /strategy` for exactly which rewrites preserve it and which do
                not.
                 Example: 6bsh31ikwkuivhtgcoa6s4.
            sweep (SweepSpecRequest):  Example: {'sampler': 'lhs', 'seed': 487221, 'samples': 100, 'objective': 'sharpe',
                'params': {'rsiPeriod': {'from': 7, 'to': 28, 'step': 1}, 'useTrendFilter': {'values': [True, False]}}}.
            base_config (SweepBaseConfig | Unset):
            equity_curve (EquityCurveRequest | Unset): Selection (`mode`/`n`/`maxPct`) plus the transform preference
                (`resample`/`differential`/`outMode`) applied by `GET .../equityCurve` whenever ITS OWN query params are absent,
                for a curve this sweep retained. The transform half never affects retention or `sweepId` — a caller can always
                override it per-request at read time regardless of what was submitted here.
            min_trade_floor (int | Unset): Trials below this trade count are flagged in each dataset's own sweep but remain
                in the results. Default: 30.
            shards (int | Unset): Requested shard count of each dataset's own sweep; 0 or omitted selects automatically.
                Default: 0.
            collection_id (str | Unset): Run every dataset in this collection that you have not deleted, less
                `excludeDatasetIds`.
                The selection is resolved and frozen when the group is submitted. A collection that does
                not exist, or is not yours, is `404`.
                 Example: dc_3f9a1c2e7b0d4a5f.
            exclude_dataset_ids (list[str] | Unset): Datasets of the collection to leave out. Only with `collectionId`. An
                id that is not in
                the collection is `400`, so a typo is not mistaken for an exclusion.
                 Example: ['ds_c41d07ab9e5f2638'].
            dataset_ids (list[str] | Unset): The datasets to run, one by one. Each must exist, be yours, not be deleted and
                have a
                ready current version.
                 Example: ['ds_3f9a1c2e7b0d4a5f', 'ds_8e2b4f19c6a03d7e'].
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
            offsets (list[str] | Unset): Several attaches in one group: the whole grid runs at each of them on every
                dataset, so
                the runs are the grid times the offsets times the datasets. All durations or all
                date-times, as for a sweep. Two that name the same moment count once. Not with `offset`.
                 Example: ['0s', '1m', '7m'].
            attach_delay (str | Unset): The time from the notice (`offset`) to the first data point the strategy sees: live,
                what
                it takes to attach a strategy after a notice. A duration as `offset` takes one: `0s`,
                `500ms`, `2s`, `1m30s`. Adds to `offset`.
    """

    strategy_id: str
    sweep: SweepSpecRequest
    base_config: SweepBaseConfig | Unset = UNSET
    equity_curve: EquityCurveRequest | Unset = UNSET
    min_trade_floor: int | Unset = 30
    shards: int | Unset = 0
    collection_id: str | Unset = UNSET
    exclude_dataset_ids: list[str] | Unset = UNSET
    dataset_ids: list[str] | Unset = UNSET
    offset: str | Unset = UNSET
    offsets: list[str] | Unset = UNSET
    attach_delay: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        strategy_id = self.strategy_id

        sweep = self.sweep.to_dict()

        base_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.base_config, Unset):
            base_config = self.base_config.to_dict()

        equity_curve: dict[str, Any] | Unset = UNSET
        if not isinstance(self.equity_curve, Unset):
            equity_curve = self.equity_curve.to_dict()

        min_trade_floor = self.min_trade_floor

        shards = self.shards

        collection_id = self.collection_id

        exclude_dataset_ids: list[str] | Unset = UNSET
        if not isinstance(self.exclude_dataset_ids, Unset):
            exclude_dataset_ids = self.exclude_dataset_ids

        dataset_ids: list[str] | Unset = UNSET
        if not isinstance(self.dataset_ids, Unset):
            dataset_ids = self.dataset_ids

        offset = self.offset

        offsets: list[str] | Unset = UNSET
        if not isinstance(self.offsets, Unset):
            offsets = self.offsets

        attach_delay = self.attach_delay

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
        if equity_curve is not UNSET:
            field_dict["equityCurve"] = equity_curve
        if min_trade_floor is not UNSET:
            field_dict["minTradeFloor"] = min_trade_floor
        if shards is not UNSET:
            field_dict["shards"] = shards
        if collection_id is not UNSET:
            field_dict["collectionId"] = collection_id
        if exclude_dataset_ids is not UNSET:
            field_dict["excludeDatasetIds"] = exclude_dataset_ids
        if dataset_ids is not UNSET:
            field_dict["datasetIds"] = dataset_ids
        if offset is not UNSET:
            field_dict["offset"] = offset
        if offsets is not UNSET:
            field_dict["offsets"] = offsets
        if attach_delay is not UNSET:
            field_dict["attachDelay"] = attach_delay

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.equity_curve_request import EquityCurveRequest
        from ..models.sweep_base_config import SweepBaseConfig
        from ..models.sweep_spec_request import SweepSpecRequest

        d = dict(src_dict)
        strategy_id = d.pop("strategyId")

        sweep = SweepSpecRequest.from_dict(d.pop("sweep"))

        _base_config = d.pop("baseConfig", UNSET)
        base_config: SweepBaseConfig | Unset
        if isinstance(_base_config, Unset):
            base_config = UNSET
        else:
            base_config = SweepBaseConfig.from_dict(_base_config)

        _equity_curve = d.pop("equityCurve", UNSET)
        equity_curve: EquityCurveRequest | Unset
        if isinstance(_equity_curve, Unset):
            equity_curve = UNSET
        else:
            equity_curve = EquityCurveRequest.from_dict(_equity_curve)

        min_trade_floor = d.pop("minTradeFloor", UNSET)

        shards = d.pop("shards", UNSET)

        collection_id = d.pop("collectionId", UNSET)

        exclude_dataset_ids = cast(list[str], d.pop("excludeDatasetIds", UNSET))

        dataset_ids = cast(list[str], d.pop("datasetIds", UNSET))

        offset = d.pop("offset", UNSET)

        offsets = cast(list[str], d.pop("offsets", UNSET))

        attach_delay = d.pop("attachDelay", UNSET)

        execute_sweep_group_request = cls(
            strategy_id=strategy_id,
            sweep=sweep,
            base_config=base_config,
            equity_curve=equity_curve,
            min_trade_floor=min_trade_floor,
            shards=shards,
            collection_id=collection_id,
            exclude_dataset_ids=exclude_dataset_ids,
            dataset_ids=dataset_ids,
            offset=offset,
            offsets=offsets,
            attach_delay=attach_delay,
        )

        execute_sweep_group_request.additional_properties = d
        return execute_sweep_group_request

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

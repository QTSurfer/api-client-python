from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_paper_pnl_bucket import LivePaperPnlBucket


T = TypeVar("T", bound="LivePaperCurvesAcrossRunsCurvesItem")


@_attrs_define
class LivePaperCurvesAcrossRunsCurvesItem:
    """
    Attributes:
        currency (str):
        initial_funding (float): The funding of the accounts added (`currency`), or of the account (`account`).
        runs (int | Unset): With `groupBy=currency`, the runs added.
        accounts (int | Unset): With `groupBy=currency`, the accounts added.
        buckets (list[LivePaperPnlBucket] | Unset): With `groupBy=currency`, the intervals of the grid, oldest first.
        run_id (str | Unset): With `groupBy=account`.
        instrument (str | Unset): With `groupBy=account`, for an account per instrument.
        points (list[list[float]] | Unset): With `groupBy=account`, `[epochMs, equity]` pairs, oldest first.
    """

    currency: str
    initial_funding: float
    runs: int | Unset = UNSET
    accounts: int | Unset = UNSET
    buckets: list[LivePaperPnlBucket] | Unset = UNSET
    run_id: str | Unset = UNSET
    instrument: str | Unset = UNSET
    points: list[list[float]] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        initial_funding = self.initial_funding

        runs = self.runs

        accounts = self.accounts

        buckets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.buckets, Unset):
            buckets = []
            for buckets_item_data in self.buckets:
                buckets_item = buckets_item_data.to_dict()
                buckets.append(buckets_item)

        run_id = self.run_id

        instrument = self.instrument

        points: list[list[float]] | Unset = UNSET
        if not isinstance(self.points, Unset):
            points = []
            for points_item_data in self.points:
                points_item = points_item_data

                points.append(points_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "currency": currency,
                "initialFunding": initial_funding,
            }
        )
        if runs is not UNSET:
            field_dict["runs"] = runs
        if accounts is not UNSET:
            field_dict["accounts"] = accounts
        if buckets is not UNSET:
            field_dict["buckets"] = buckets
        if run_id is not UNSET:
            field_dict["runId"] = run_id
        if instrument is not UNSET:
            field_dict["instrument"] = instrument
        if points is not UNSET:
            field_dict["points"] = points

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_pnl_bucket import LivePaperPnlBucket

        d = dict(src_dict)
        currency = d.pop("currency")

        initial_funding = d.pop("initialFunding")

        runs = d.pop("runs", UNSET)

        accounts = d.pop("accounts", UNSET)

        _buckets = d.pop("buckets", UNSET)
        buckets: list[LivePaperPnlBucket] | Unset = UNSET
        if _buckets is not UNSET:
            buckets = []
            for buckets_item_data in _buckets:
                buckets_item = LivePaperPnlBucket.from_dict(buckets_item_data)

                buckets.append(buckets_item)

        run_id = d.pop("runId", UNSET)

        instrument = d.pop("instrument", UNSET)

        _points = d.pop("points", UNSET)
        points: list[list[float]] | Unset = UNSET
        if _points is not UNSET:
            points = []
            for points_item_data in _points:
                points_item = cast(list[float], points_item_data)

                points.append(points_item)

        live_paper_curves_across_runs_curves_item = cls(
            currency=currency,
            initial_funding=initial_funding,
            runs=runs,
            accounts=accounts,
            buckets=buckets,
            run_id=run_id,
            instrument=instrument,
            points=points,
        )

        live_paper_curves_across_runs_curves_item.additional_properties = d
        return live_paper_curves_across_runs_curves_item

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

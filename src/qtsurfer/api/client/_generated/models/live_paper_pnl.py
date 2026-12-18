from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_paper_pnl_interval import LivePaperPnlInterval
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_paper_pnl_bucket import LivePaperPnlBucket


T = TypeVar("T", bound="LivePaperPnl")


@_attrs_define
class LivePaperPnl:
    """
    Attributes:
        interval (LivePaperPnlInterval):
        buckets (list[LivePaperPnlBucket]):
        currency (str | Unset):
        instrument (str | Unset):
        as_of_ms (int | Unset):
    """

    interval: LivePaperPnlInterval
    buckets: list[LivePaperPnlBucket]
    currency: str | Unset = UNSET
    instrument: str | Unset = UNSET
    as_of_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        interval = self.interval.value

        buckets = []
        for buckets_item_data in self.buckets:
            buckets_item = buckets_item_data.to_dict()
            buckets.append(buckets_item)

        currency = self.currency

        instrument = self.instrument

        as_of_ms = self.as_of_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "interval": interval,
                "buckets": buckets,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency
        if instrument is not UNSET:
            field_dict["instrument"] = instrument
        if as_of_ms is not UNSET:
            field_dict["asOfMs"] = as_of_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_pnl_bucket import LivePaperPnlBucket

        d = dict(src_dict)
        interval = LivePaperPnlInterval(d.pop("interval"))

        buckets = []
        _buckets = d.pop("buckets")
        for buckets_item_data in _buckets:
            buckets_item = LivePaperPnlBucket.from_dict(buckets_item_data)

            buckets.append(buckets_item)

        currency = d.pop("currency", UNSET)

        instrument = d.pop("instrument", UNSET)

        as_of_ms = d.pop("asOfMs", UNSET)

        live_paper_pnl = cls(
            interval=interval,
            buckets=buckets,
            currency=currency,
            instrument=instrument,
            as_of_ms=as_of_ms,
        )

        live_paper_pnl.additional_properties = d
        return live_paper_pnl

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

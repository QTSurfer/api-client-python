from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.exchange_listing_event import ExchangeListingEvent
    from ..models.public_live_list_links import PublicLiveListLinks


T = TypeVar("T", bound="ExchangeListingPage")


@_attrs_define
class ExchangeListingPage:
    """One page of an exchange's listing events, newest first, held back by the delay of your plan.

    Attributes:
        events (list[ExchangeListingEvent]):
        delay_seconds (int): How old, in seconds, an event has to be before your plan shows it. `0` shows an event at
            once. Example: 3600.
        visible_until_ms (int): The last moment, epoch ms, an event may have to be in this answer, which is now less
            `delaySeconds`. An event of exactly that moment is in it.
        field_links (PublicLiveListLinks | Unset): Present only when another page exists.
    """

    events: list[ExchangeListingEvent]
    delay_seconds: int
    visible_until_ms: int
    field_links: PublicLiveListLinks | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        events = []
        for events_item_data in self.events:
            events_item = events_item_data.to_dict()
            events.append(events_item)

        delay_seconds = self.delay_seconds

        visible_until_ms = self.visible_until_ms

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "events": events,
                "delaySeconds": delay_seconds,
                "visibleUntilMs": visible_until_ms,
            }
        )
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.exchange_listing_event import ExchangeListingEvent
        from ..models.public_live_list_links import PublicLiveListLinks

        d = dict(src_dict)
        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = ExchangeListingEvent.from_dict(events_item_data)

            events.append(events_item)

        delay_seconds = d.pop("delaySeconds")

        visible_until_ms = d.pop("visibleUntilMs")

        _field_links = d.pop("_links", UNSET)
        field_links: PublicLiveListLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = PublicLiveListLinks.from_dict(_field_links)

        exchange_listing_page = cls(
            events=events,
            delay_seconds=delay_seconds,
            visible_until_ms=visible_until_ms,
            field_links=field_links,
        )

        exchange_listing_page.additional_properties = d
        return exchange_listing_page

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

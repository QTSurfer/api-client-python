from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_run_feed_subscriptions_item import LiveRunFeedSubscriptionsItem


T = TypeVar("T", bound="LiveRunFeed")


@_attrs_define
class LiveRunFeed:
    """What feeds the run: the signal channel subscriptions that deliver sources to it, and whether
    anything does. Only `GET /live/{runId}` and `GET /strategy/{strategyId}/live` carry it; absent
    when it cannot be read at that moment, which does not change the run.

        Attributes:
            fed (bool): Whether the run has something to read: a subscription that feeds it, or a source of its own.
            subscriptions (list[LiveRunFeedSubscriptionsItem]): Your active subscriptions that feed this run, the oldest
                first. Empty when none does.
            warning (str | Unset): Present only on a run that waits for a source (`state: WAITING`) and that nothing feeds:
                it will go on waiting until a subscription delivers to it or a source is attached.
    """

    fed: bool
    subscriptions: list[LiveRunFeedSubscriptionsItem]
    warning: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fed = self.fed

        subscriptions = []
        for subscriptions_item_data in self.subscriptions:
            subscriptions_item = subscriptions_item_data.to_dict()
            subscriptions.append(subscriptions_item)

        warning = self.warning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fed": fed,
                "subscriptions": subscriptions,
            }
        )
        if warning is not UNSET:
            field_dict["warning"] = warning

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_run_feed_subscriptions_item import LiveRunFeedSubscriptionsItem

        d = dict(src_dict)
        fed = d.pop("fed")

        subscriptions = []
        _subscriptions = d.pop("subscriptions")
        for subscriptions_item_data in _subscriptions:
            subscriptions_item = LiveRunFeedSubscriptionsItem.from_dict(subscriptions_item_data)

            subscriptions.append(subscriptions_item)

        warning = d.pop("warning", UNSET)

        live_run_feed = cls(
            fed=fed,
            subscriptions=subscriptions,
            warning=warning,
        )

        live_run_feed.additional_properties = d
        return live_run_feed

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

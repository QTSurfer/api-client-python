from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LiveRunFeedSubscriptionsItem")


@_attrs_define
class LiveRunFeedSubscriptionsItem:
    """
    Attributes:
        subscription_id (str):
        channel_id (str):
        channel_name (str):
        max_runs (int): The runs the subscription can feed at once.
        runs_fed (int): The runs it feeds now, this one included.
        slots_left (int): The runs it can still take, `maxRuns` minus `runsFed`.
    """

    subscription_id: str
    channel_id: str
    channel_name: str
    max_runs: int
    runs_fed: int
    slots_left: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subscription_id = self.subscription_id

        channel_id = self.channel_id

        channel_name = self.channel_name

        max_runs = self.max_runs

        runs_fed = self.runs_fed

        slots_left = self.slots_left

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "subscriptionId": subscription_id,
                "channelId": channel_id,
                "channelName": channel_name,
                "maxRuns": max_runs,
                "runsFed": runs_fed,
                "slotsLeft": slots_left,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subscription_id = d.pop("subscriptionId")

        channel_id = d.pop("channelId")

        channel_name = d.pop("channelName")

        max_runs = d.pop("maxRuns")

        runs_fed = d.pop("runsFed")

        slots_left = d.pop("slotsLeft")

        live_run_feed_subscriptions_item = cls(
            subscription_id=subscription_id,
            channel_id=channel_id,
            channel_name=channel_name,
            max_runs=max_runs,
            runs_fed=runs_fed,
            slots_left=slots_left,
        )

        live_run_feed_subscriptions_item.additional_properties = d
        return live_run_feed_subscriptions_item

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

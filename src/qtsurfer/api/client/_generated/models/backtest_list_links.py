from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.backtest_list_links_next import BacktestListLinksNext


T = TypeVar("T", bound="BacktestListLinks")


@_attrs_define
class BacktestListLinks:
    """Present only when there is another page.

    Attributes:
        next_ (BacktestListLinksNext):
    """

    next_: BacktestListLinksNext
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        next_ = self.next_.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "next": next_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.backtest_list_links_next import BacktestListLinksNext

        d = dict(src_dict)
        next_ = BacktestListLinksNext.from_dict(d.pop("next"))

        backtest_list_links = cls(
            next_=next_,
        )

        backtest_list_links.additional_properties = d
        return backtest_list_links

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

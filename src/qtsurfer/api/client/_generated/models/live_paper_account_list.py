from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_paper_account_list_links import LivePaperAccountListLinks
    from ..models.live_paper_run_account import LivePaperRunAccount


T = TypeVar("T", bound="LivePaperAccountList")


@_attrs_define
class LivePaperAccountList:
    """
    Attributes:
        accounts (list[LivePaperRunAccount]):
        field_links (LivePaperAccountListLinks | Unset):
    """

    accounts: list[LivePaperRunAccount]
    field_links: LivePaperAccountListLinks | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        accounts = []
        for accounts_item_data in self.accounts:
            accounts_item = accounts_item_data.to_dict()
            accounts.append(accounts_item)

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "accounts": accounts,
            }
        )
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_account_list_links import LivePaperAccountListLinks
        from ..models.live_paper_run_account import LivePaperRunAccount

        d = dict(src_dict)
        accounts = []
        _accounts = d.pop("accounts")
        for accounts_item_data in _accounts:
            accounts_item = LivePaperRunAccount.from_dict(accounts_item_data)

            accounts.append(accounts_item)

        _field_links = d.pop("_links", UNSET)
        field_links: LivePaperAccountListLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = LivePaperAccountListLinks.from_dict(_field_links)

        live_paper_account_list = cls(
            accounts=accounts,
            field_links=field_links,
        )

        live_paper_account_list.additional_properties = d
        return live_paper_account_list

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

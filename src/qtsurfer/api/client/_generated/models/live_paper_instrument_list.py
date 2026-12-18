from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_paper_instrument_list_account_mode import LivePaperInstrumentListAccountMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_paper_instrument_item import LivePaperInstrumentItem
    from ..models.live_paper_instrument_list_links import LivePaperInstrumentListLinks


T = TypeVar("T", bound="LivePaperInstrumentList")


@_attrs_define
class LivePaperInstrumentList:
    """
    Attributes:
        account_mode (LivePaperInstrumentListAccountMode):
        instruments (list[LivePaperInstrumentItem]):
        field_links (LivePaperInstrumentListLinks | Unset):
    """

    account_mode: LivePaperInstrumentListAccountMode
    instruments: list[LivePaperInstrumentItem]
    field_links: LivePaperInstrumentListLinks | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_mode = self.account_mode.value

        instruments = []
        for instruments_item_data in self.instruments:
            instruments_item = instruments_item_data.to_dict()
            instruments.append(instruments_item)

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "accountMode": account_mode,
                "instruments": instruments,
            }
        )
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_instrument_item import LivePaperInstrumentItem
        from ..models.live_paper_instrument_list_links import LivePaperInstrumentListLinks

        d = dict(src_dict)
        account_mode = LivePaperInstrumentListAccountMode(d.pop("accountMode"))

        instruments = []
        _instruments = d.pop("instruments")
        for instruments_item_data in _instruments:
            instruments_item = LivePaperInstrumentItem.from_dict(instruments_item_data)

            instruments.append(instruments_item)

        _field_links = d.pop("_links", UNSET)
        field_links: LivePaperInstrumentListLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = LivePaperInstrumentListLinks.from_dict(_field_links)

        live_paper_instrument_list = cls(
            account_mode=account_mode,
            instruments=instruments,
            field_links=field_links,
        )

        live_paper_instrument_list.additional_properties = d
        return live_paper_instrument_list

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

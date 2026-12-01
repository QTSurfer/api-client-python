from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_instrument_attachment import LiveInstrumentAttachment
    from ..models.live_instrument_paper import LiveInstrumentPaper
    from ..models.live_instrument_source import LiveInstrumentSource


T = TypeVar("T", bound="LiveInstrument")


@_attrs_define
class LiveInstrument:
    """
    Attributes:
        id (str): The instrument as the run's source names it (for a pool, its address).
        source (LiveInstrumentSource):
        symbol (str | Unset): Its symbol, as signals and trades carry it, when known.
        name (str | Unset): The `name` the notice that attached it gave it.
        attachment (LiveInstrumentAttachment | Unset): Its latest attachment (see `LiveAttachment`, whose `transitions`
            say more).
        first_signal_at_ms (int | Unset): When the oldest of its signals still retained was produced, in the stage the
            run is in.
        last_signal_at_ms (int | Unset): When the newest was produced.
        paper (LiveInstrumentPaper | Unset): What the run's paper trading closed in it.
    """

    id: str
    source: LiveInstrumentSource
    symbol: str | Unset = UNSET
    name: str | Unset = UNSET
    attachment: LiveInstrumentAttachment | Unset = UNSET
    first_signal_at_ms: int | Unset = UNSET
    last_signal_at_ms: int | Unset = UNSET
    paper: LiveInstrumentPaper | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        source = self.source.to_dict()

        symbol = self.symbol

        name = self.name

        attachment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = self.attachment.to_dict()

        first_signal_at_ms = self.first_signal_at_ms

        last_signal_at_ms = self.last_signal_at_ms

        paper: dict[str, Any] | Unset = UNSET
        if not isinstance(self.paper, Unset):
            paper = self.paper.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "source": source,
            }
        )
        if symbol is not UNSET:
            field_dict["symbol"] = symbol
        if name is not UNSET:
            field_dict["name"] = name
        if attachment is not UNSET:
            field_dict["attachment"] = attachment
        if first_signal_at_ms is not UNSET:
            field_dict["firstSignalAtMs"] = first_signal_at_ms
        if last_signal_at_ms is not UNSET:
            field_dict["lastSignalAtMs"] = last_signal_at_ms
        if paper is not UNSET:
            field_dict["paper"] = paper

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_instrument_attachment import LiveInstrumentAttachment
        from ..models.live_instrument_paper import LiveInstrumentPaper
        from ..models.live_instrument_source import LiveInstrumentSource

        d = dict(src_dict)
        id = d.pop("id")

        source = LiveInstrumentSource.from_dict(d.pop("source"))

        symbol = d.pop("symbol", UNSET)

        name = d.pop("name", UNSET)

        _attachment = d.pop("attachment", UNSET)
        attachment: LiveInstrumentAttachment | Unset
        if isinstance(_attachment, Unset):
            attachment = UNSET
        else:
            attachment = LiveInstrumentAttachment.from_dict(_attachment)

        first_signal_at_ms = d.pop("firstSignalAtMs", UNSET)

        last_signal_at_ms = d.pop("lastSignalAtMs", UNSET)

        _paper = d.pop("paper", UNSET)
        paper: LiveInstrumentPaper | Unset
        if isinstance(_paper, Unset):
            paper = UNSET
        else:
            paper = LiveInstrumentPaper.from_dict(_paper)

        live_instrument = cls(
            id=id,
            source=source,
            symbol=symbol,
            name=name,
            attachment=attachment,
            first_signal_at_ms=first_signal_at_ms,
            last_signal_at_ms=last_signal_at_ms,
            paper=paper,
        )

        live_instrument.additional_properties = d
        return live_instrument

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

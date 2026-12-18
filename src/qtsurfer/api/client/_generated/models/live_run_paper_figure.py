from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_run_paper_figure_account_mode import LiveRunPaperFigureAccountMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="LiveRunPaperFigure")


@_attrs_define
class LiveRunPaperFigure:
    """A paper run's figure in `GET /live`, the first of its totals (currencies in order).

    Attributes:
        account_mode (LiveRunPaperFigureAccountMode):
        currency (str | Unset):
        total_pnl (float | Unset):
        total_pnl_pct (float | Unset):
        realised_pnl_pct (float | Unset):
        partial (bool | Unset):
        as_of_ms (int | Unset):
    """

    account_mode: LiveRunPaperFigureAccountMode
    currency: str | Unset = UNSET
    total_pnl: float | Unset = UNSET
    total_pnl_pct: float | Unset = UNSET
    realised_pnl_pct: float | Unset = UNSET
    partial: bool | Unset = UNSET
    as_of_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_mode = self.account_mode.value

        currency = self.currency

        total_pnl = self.total_pnl

        total_pnl_pct = self.total_pnl_pct

        realised_pnl_pct = self.realised_pnl_pct

        partial = self.partial

        as_of_ms = self.as_of_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "accountMode": account_mode,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency
        if total_pnl is not UNSET:
            field_dict["totalPnl"] = total_pnl
        if total_pnl_pct is not UNSET:
            field_dict["totalPnlPct"] = total_pnl_pct
        if realised_pnl_pct is not UNSET:
            field_dict["realisedPnlPct"] = realised_pnl_pct
        if partial is not UNSET:
            field_dict["partial"] = partial
        if as_of_ms is not UNSET:
            field_dict["asOfMs"] = as_of_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_mode = LiveRunPaperFigureAccountMode(d.pop("accountMode"))

        currency = d.pop("currency", UNSET)

        total_pnl = d.pop("totalPnl", UNSET)

        total_pnl_pct = d.pop("totalPnlPct", UNSET)

        realised_pnl_pct = d.pop("realisedPnlPct", UNSET)

        partial = d.pop("partial", UNSET)

        as_of_ms = d.pop("asOfMs", UNSET)

        live_run_paper_figure = cls(
            account_mode=account_mode,
            currency=currency,
            total_pnl=total_pnl,
            total_pnl_pct=total_pnl_pct,
            realised_pnl_pct=realised_pnl_pct,
            partial=partial,
            as_of_ms=as_of_ms,
        )

        live_run_paper_figure.additional_properties = d
        return live_run_paper_figure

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

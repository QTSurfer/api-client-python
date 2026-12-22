from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.signal_notice_request_data import SignalNoticeRequestData
    from ..models.signal_notice_source import SignalNoticeSource


T = TypeVar("T", bound="SignalNoticeRequest")


@_attrs_define
class SignalNoticeRequest:
    """
    Attributes:
        source (SignalNoticeSource): The instrument a notice is about: `LiveSourceRequest` without `type`, which is the
            subscription's to say, and with the instruments named one by one.
        ref (str | Unset): A string of yours that names the alert, not the instrument (`source` says which). Sending the
            same `ref` to the same channel while the notice it made has not expired answers that notice; once it has
            expired, the same `ref` makes a new notice.
        expires_in (int | Unset): Seconds the notice is worth acting on. A delivery not made by then is `EXPIRED`.
            Default: 300.
        data (SignalNoticeRequestData | Unset): Anything else you want subscribers to read with the notice: up to 32
            entries, each key starting with a letter (letters of either case, digits, `_`, parts separated by `.`, up to 64
            characters; the case is kept as sent, and two keys that differ only in case are `400`) and each value a text, a
            number or a boolean, kept and returned as text (`NoticeDataValue`). The rules are those of a backtest's
            `attachContext`. It is shown with the delivery, and the strategy of the run the notice feeds reads it in
            `onAttach` (see the Signals guide).
    """

    source: SignalNoticeSource
    ref: str | Unset = UNSET
    expires_in: int | Unset = 300
    data: SignalNoticeRequestData | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        source = self.source.to_dict()

        ref = self.ref

        expires_in = self.expires_in

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "source": source,
            }
        )
        if ref is not UNSET:
            field_dict["ref"] = ref
        if expires_in is not UNSET:
            field_dict["expiresIn"] = expires_in
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.signal_notice_request_data import SignalNoticeRequestData
        from ..models.signal_notice_source import SignalNoticeSource

        d = dict(src_dict)
        source = SignalNoticeSource.from_dict(d.pop("source"))

        ref = d.pop("ref", UNSET)

        expires_in = d.pop("expiresIn", UNSET)

        _data = d.pop("data", UNSET)
        data: SignalNoticeRequestData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = SignalNoticeRequestData.from_dict(_data)

        signal_notice_request = cls(
            source=source,
            ref=ref,
            expires_in=expires_in,
            data=data,
        )

        return signal_notice_request

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_signals_upload import LiveSignalsUpload
from ..types import UNSET, Unset

T = TypeVar("T", bound="LiveAttachmentSignals")


@_attrs_define
class LiveAttachmentSignals:
    """The recording of one attachment's signals.

    Attributes:
        attachment_id (str):
        signals_upload (LiveSignalsUpload | Unset): How the recording of an attachment's signals ended, on a run started
            with `storeSignals`. Absent while the
            signals are still being recorded or the files written, and on a run that does not record.
            `Done`: the files hold the recording. `Failed`: it could not be stored. `Skipped`: there was nothing to record,
            or the recording was cut short because your storage was full, and then the files hold what had been recorded.
            `Deleted`: you deleted the files.
        signal_count (int | Unset): The signals in the files. Present with `signalsUpload` `Done` or `Skipped`.
        signals_upload_reason (str | Unset): A sentence on why `signalsUpload` is `Failed` or `Skipped`. Do not parse
            it.
        signals_events_url (str | Unset): Where to download the events file, a Lastra file with every recorded signal
            that is not an `info`. Absent when there is none to download.
        signals_series_url (str | Unset): Where to download the series file, a Lastra file with the recorded `info`
            signals. Absent when there is none to download.
    """

    attachment_id: str
    signals_upload: LiveSignalsUpload | Unset = UNSET
    signal_count: int | Unset = UNSET
    signals_upload_reason: str | Unset = UNSET
    signals_events_url: str | Unset = UNSET
    signals_series_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attachment_id = self.attachment_id

        signals_upload: str | Unset = UNSET
        if not isinstance(self.signals_upload, Unset):
            signals_upload = self.signals_upload.value

        signal_count = self.signal_count

        signals_upload_reason = self.signals_upload_reason

        signals_events_url = self.signals_events_url

        signals_series_url = self.signals_series_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attachmentId": attachment_id,
            }
        )
        if signals_upload is not UNSET:
            field_dict["signalsUpload"] = signals_upload
        if signal_count is not UNSET:
            field_dict["signalCount"] = signal_count
        if signals_upload_reason is not UNSET:
            field_dict["signalsUploadReason"] = signals_upload_reason
        if signals_events_url is not UNSET:
            field_dict["signalsEventsUrl"] = signals_events_url
        if signals_series_url is not UNSET:
            field_dict["signalsSeriesUrl"] = signals_series_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attachment_id = d.pop("attachmentId")

        _signals_upload = d.pop("signalsUpload", UNSET)
        signals_upload: LiveSignalsUpload | Unset
        if isinstance(_signals_upload, Unset):
            signals_upload = UNSET
        else:
            signals_upload = LiveSignalsUpload(_signals_upload)

        signal_count = d.pop("signalCount", UNSET)

        signals_upload_reason = d.pop("signalsUploadReason", UNSET)

        signals_events_url = d.pop("signalsEventsUrl", UNSET)

        signals_series_url = d.pop("signalsSeriesUrl", UNSET)

        live_attachment_signals = cls(
            attachment_id=attachment_id,
            signals_upload=signals_upload,
            signal_count=signal_count,
            signals_upload_reason=signals_upload_reason,
            signals_events_url=signals_events_url,
            signals_series_url=signals_series_url,
        )

        live_attachment_signals.additional_properties = d
        return live_attachment_signals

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

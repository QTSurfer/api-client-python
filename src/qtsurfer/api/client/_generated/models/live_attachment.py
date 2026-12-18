from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_signals_upload import LiveSignalsUpload
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_attachment_data import LiveAttachmentData
    from ..models.live_attachment_transition import LiveAttachmentTransition
    from ..models.live_source import LiveSource


T = TypeVar("T", bound="LiveAttachment")


@_attrs_define
class LiveAttachment:
    """One market-data source attached to a live run.

    Attributes:
        attachment_id (str):
        source (LiveSource): One market-data source a live run reads. A run starts with one, or none, and more can be
            attached afterwards on the same market feed (see `attachments`).
        state (str): `ATTACHING` (accepted; it takes effect at `effectiveAtMs`), `ATTACHED` (the run is reading it),
            `DETACHING` (a detach is accepted), `DETACHED` (the run no longer reads it) or `REFUSED` (the platform could not
            follow it; the run stays as it was). The set may grow: read an unknown value as a source in transition.
        created_at_ms (int):
        warm_from (int | Unset): The seconds of warm-up in effect for this source.
        resolve_instrument (bool | Unset): The value in effect for this source: how the strategy is told of a `dex`
            pool. See "The instrument of a pool" in the Live execution guide.
        ref (str | Unset): The `ref` it was attached with, when there was one.
        reason (str | Unset): Why it is `DETACHED` or `REFUSED`, when there is something to say: `OWNER` (you detached
            it), `REFUSED` (the platform refused it), `POOL_GONE` (a `dex` pool stopped being followed), `CAPACITY` (the
            platform has no room to follow it), `STRATEGY` (the strategy asked for it) or `NO_DATA` (the platform has had no
            data for the source for a while: an instrument of a centralized exchange that it does not capture, or a `dex`
            pool or token whose data does not arrive). The set may grow.
        message (str | Unset): A sentence saying more about a `REFUSED` attachment. Do not parse it.
        data (LiveAttachmentData | Unset): What the notice that made this attachment carried in its `data`, as text, the
            same keys and values the strategy reads in `onAttach`. Absent for an attachment that does not come from a notice
            and for a notice that carried none.
        effective_at_ms (int | Unset): Epoch milliseconds, when the last change to this attachment takes effect.
        signals_upload (LiveSignalsUpload | Unset): How the recording of an attachment's signals ended, on a run started
            with `storeSignals`. Absent while the
            signals are still being recorded or the files written, and on a run that does not record.
            `Done`: the files hold the recording. `Failed`: it could not be stored. `Skipped`: there was nothing to record,
            or the recording was cut short because your storage was full, and then the files hold what had been recorded.
            `Deleted`: you deleted the files.
        signal_count (int | Unset): The signals in the recording's files. Present with `signalsUpload` `Done` or
            `Skipped`.
        signals_upload_reason (str | Unset): A sentence on why `signalsUpload` is `Failed` or `Skipped`. Do not parse
            it.
        transitions (list[LiveAttachmentTransition] | Unset): Every change of this attachment, oldest first: each new
            `state`, or the same state with a new `reason` or
            `message`, and when it happened. So for a source the run let go you can tell since when it was read, and
            read the `message` of an earlier refusal. An attachment made before this was kept has one entry, its state
            at that time.
    """

    attachment_id: str
    source: LiveSource
    state: str
    created_at_ms: int
    warm_from: int | Unset = UNSET
    resolve_instrument: bool | Unset = UNSET
    ref: str | Unset = UNSET
    reason: str | Unset = UNSET
    message: str | Unset = UNSET
    data: LiveAttachmentData | Unset = UNSET
    effective_at_ms: int | Unset = UNSET
    signals_upload: LiveSignalsUpload | Unset = UNSET
    signal_count: int | Unset = UNSET
    signals_upload_reason: str | Unset = UNSET
    transitions: list[LiveAttachmentTransition] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attachment_id = self.attachment_id

        source = self.source.to_dict()

        state = self.state

        created_at_ms = self.created_at_ms

        warm_from = self.warm_from

        resolve_instrument = self.resolve_instrument

        ref = self.ref

        reason = self.reason

        message = self.message

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        effective_at_ms = self.effective_at_ms

        signals_upload: str | Unset = UNSET
        if not isinstance(self.signals_upload, Unset):
            signals_upload = self.signals_upload.value

        signal_count = self.signal_count

        signals_upload_reason = self.signals_upload_reason

        transitions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.transitions, Unset):
            transitions = []
            for transitions_item_data in self.transitions:
                transitions_item = transitions_item_data.to_dict()
                transitions.append(transitions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attachmentId": attachment_id,
                "source": source,
                "state": state,
                "createdAtMs": created_at_ms,
            }
        )
        if warm_from is not UNSET:
            field_dict["warmFrom"] = warm_from
        if resolve_instrument is not UNSET:
            field_dict["resolveInstrument"] = resolve_instrument
        if ref is not UNSET:
            field_dict["ref"] = ref
        if reason is not UNSET:
            field_dict["reason"] = reason
        if message is not UNSET:
            field_dict["message"] = message
        if data is not UNSET:
            field_dict["data"] = data
        if effective_at_ms is not UNSET:
            field_dict["effectiveAtMs"] = effective_at_ms
        if signals_upload is not UNSET:
            field_dict["signalsUpload"] = signals_upload
        if signal_count is not UNSET:
            field_dict["signalCount"] = signal_count
        if signals_upload_reason is not UNSET:
            field_dict["signalsUploadReason"] = signals_upload_reason
        if transitions is not UNSET:
            field_dict["transitions"] = transitions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_attachment_data import LiveAttachmentData
        from ..models.live_attachment_transition import LiveAttachmentTransition
        from ..models.live_source import LiveSource

        d = dict(src_dict)
        attachment_id = d.pop("attachmentId")

        source = LiveSource.from_dict(d.pop("source"))

        state = d.pop("state")

        created_at_ms = d.pop("createdAtMs")

        warm_from = d.pop("warmFrom", UNSET)

        resolve_instrument = d.pop("resolveInstrument", UNSET)

        ref = d.pop("ref", UNSET)

        reason = d.pop("reason", UNSET)

        message = d.pop("message", UNSET)

        _data = d.pop("data", UNSET)
        data: LiveAttachmentData | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = LiveAttachmentData.from_dict(_data)

        effective_at_ms = d.pop("effectiveAtMs", UNSET)

        _signals_upload = d.pop("signalsUpload", UNSET)
        signals_upload: LiveSignalsUpload | Unset
        if isinstance(_signals_upload, Unset):
            signals_upload = UNSET
        else:
            signals_upload = LiveSignalsUpload(_signals_upload)

        signal_count = d.pop("signalCount", UNSET)

        signals_upload_reason = d.pop("signalsUploadReason", UNSET)

        _transitions = d.pop("transitions", UNSET)
        transitions: list[LiveAttachmentTransition] | Unset = UNSET
        if _transitions is not UNSET:
            transitions = []
            for transitions_item_data in _transitions:
                transitions_item = LiveAttachmentTransition.from_dict(transitions_item_data)

                transitions.append(transitions_item)

        live_attachment = cls(
            attachment_id=attachment_id,
            source=source,
            state=state,
            created_at_ms=created_at_ms,
            warm_from=warm_from,
            resolve_instrument=resolve_instrument,
            ref=ref,
            reason=reason,
            message=message,
            data=data,
            effective_at_ms=effective_at_ms,
            signals_upload=signals_upload,
            signal_count=signal_count,
            signals_upload_reason=signals_upload_reason,
            transitions=transitions,
        )

        live_attachment.additional_properties = d
        return live_attachment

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

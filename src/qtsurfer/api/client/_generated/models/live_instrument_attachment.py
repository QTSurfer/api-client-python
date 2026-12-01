from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LiveInstrumentAttachment")


@_attrs_define
class LiveInstrumentAttachment:
    """Its latest attachment (see `LiveAttachment`, whose `transitions` say more).

    Attributes:
        attachment_id (str | Unset):
        state (str | Unset):
        reason (str | Unset):
        message (str | Unset):
        created_at_ms (int | Unset):
        effective_at_ms (int | Unset):
    """

    attachment_id: str | Unset = UNSET
    state: str | Unset = UNSET
    reason: str | Unset = UNSET
    message: str | Unset = UNSET
    created_at_ms: int | Unset = UNSET
    effective_at_ms: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attachment_id = self.attachment_id

        state = self.state

        reason = self.reason

        message = self.message

        created_at_ms = self.created_at_ms

        effective_at_ms = self.effective_at_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if attachment_id is not UNSET:
            field_dict["attachmentId"] = attachment_id
        if state is not UNSET:
            field_dict["state"] = state
        if reason is not UNSET:
            field_dict["reason"] = reason
        if message is not UNSET:
            field_dict["message"] = message
        if created_at_ms is not UNSET:
            field_dict["createdAtMs"] = created_at_ms
        if effective_at_ms is not UNSET:
            field_dict["effectiveAtMs"] = effective_at_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attachment_id = d.pop("attachmentId", UNSET)

        state = d.pop("state", UNSET)

        reason = d.pop("reason", UNSET)

        message = d.pop("message", UNSET)

        created_at_ms = d.pop("createdAtMs", UNSET)

        effective_at_ms = d.pop("effectiveAtMs", UNSET)

        live_instrument_attachment = cls(
            attachment_id=attachment_id,
            state=state,
            reason=reason,
            message=message,
            created_at_ms=created_at_ms,
            effective_at_ms=effective_at_ms,
        )

        live_instrument_attachment.additional_properties = d
        return live_instrument_attachment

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

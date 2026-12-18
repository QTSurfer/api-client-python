from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AcceptedJob")


@_attrs_define
class AcceptedJob:
    """Response returned by async endpoints (`202 Accepted`). The `jobId` is deterministic for the
    same input parameters — repeated calls with identical params return the same id. The id of
    a backtest or a sweep also changes when the platform's engine does.

        Example:
            {'jobId': '13RBLGQlPnfDjO6wyKSX8i'}

        Attributes:
            job_id (str): Unique job identifier; use this to poll for completion. For a sweep, pass this same value as the
                `requestId` path parameter to `executeSweep` — same identifier, different name at that call site. Example:
                13RBLGQlPnfDjO6wyKSX8i.
    """

    job_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        job_id = self.job_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "jobId": job_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        job_id = d.pop("jobId")

        accepted_job = cls(
            job_id=job_id,
        )

        accepted_job.additional_properties = d
        return accepted_job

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

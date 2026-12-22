from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Plan")


@_attrs_define
class Plan:
    """One plan of the platform and its limits. Each limit has the meaning of the field of the same
    name of `Account`, which holds your own plan's: this one is what a subscriber to the plan
    gets. A limit that is the largest whole number has no cap of the plan.

        Attributes:
            id (str): The plan's id, as `Account.tier` names it. Example: free.
            max_execute (int):
            max_range_days (int):
            max_sweep_cartesian (int):
            max_import_range_hours (int):
            max_cex_import_range_hours (int):
            max_concurrent_imports (int):
            max_datasets (int):
            max_dataset_bytes (int):
            max_total_storage_bytes (int):
            max_live_runs (int):
            max_detached_runs (int):
            sandbox_min_minutes (int):
            max_dex_pools (int):
            live_instrument_wildcard (bool):
            max_cex_history_days (int | Unset):
            max_cex_import_instruments_per_month (int | Unset):
            max_collections (int | Unset):
            listing_delay_seconds (int | Unset):
            max_live_instruments_per_run (int | Unset): Absent when `liveInstrumentWildcard` is `true`, which lifts the cap.
    """

    id: str
    max_execute: int
    max_range_days: int
    max_sweep_cartesian: int
    max_import_range_hours: int
    max_cex_import_range_hours: int
    max_concurrent_imports: int
    max_datasets: int
    max_dataset_bytes: int
    max_total_storage_bytes: int
    max_live_runs: int
    max_detached_runs: int
    sandbox_min_minutes: int
    max_dex_pools: int
    live_instrument_wildcard: bool
    max_cex_history_days: int | Unset = UNSET
    max_cex_import_instruments_per_month: int | Unset = UNSET
    max_collections: int | Unset = UNSET
    listing_delay_seconds: int | Unset = UNSET
    max_live_instruments_per_run: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        max_execute = self.max_execute

        max_range_days = self.max_range_days

        max_sweep_cartesian = self.max_sweep_cartesian

        max_import_range_hours = self.max_import_range_hours

        max_cex_import_range_hours = self.max_cex_import_range_hours

        max_concurrent_imports = self.max_concurrent_imports

        max_datasets = self.max_datasets

        max_dataset_bytes = self.max_dataset_bytes

        max_total_storage_bytes = self.max_total_storage_bytes

        max_live_runs = self.max_live_runs

        max_detached_runs = self.max_detached_runs

        sandbox_min_minutes = self.sandbox_min_minutes

        max_dex_pools = self.max_dex_pools

        live_instrument_wildcard = self.live_instrument_wildcard

        max_cex_history_days = self.max_cex_history_days

        max_cex_import_instruments_per_month = self.max_cex_import_instruments_per_month

        max_collections = self.max_collections

        listing_delay_seconds = self.listing_delay_seconds

        max_live_instruments_per_run = self.max_live_instruments_per_run

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "maxExecute": max_execute,
                "maxRangeDays": max_range_days,
                "maxSweepCartesian": max_sweep_cartesian,
                "maxImportRangeHours": max_import_range_hours,
                "maxCexImportRangeHours": max_cex_import_range_hours,
                "maxConcurrentImports": max_concurrent_imports,
                "maxDatasets": max_datasets,
                "maxDatasetBytes": max_dataset_bytes,
                "maxTotalStorageBytes": max_total_storage_bytes,
                "maxLiveRuns": max_live_runs,
                "maxDetachedRuns": max_detached_runs,
                "sandboxMinMinutes": sandbox_min_minutes,
                "maxDexPools": max_dex_pools,
                "liveInstrumentWildcard": live_instrument_wildcard,
            }
        )
        if max_cex_history_days is not UNSET:
            field_dict["maxCexHistoryDays"] = max_cex_history_days
        if max_cex_import_instruments_per_month is not UNSET:
            field_dict["maxCexImportInstrumentsPerMonth"] = max_cex_import_instruments_per_month
        if max_collections is not UNSET:
            field_dict["maxCollections"] = max_collections
        if listing_delay_seconds is not UNSET:
            field_dict["listingDelaySeconds"] = listing_delay_seconds
        if max_live_instruments_per_run is not UNSET:
            field_dict["maxLiveInstrumentsPerRun"] = max_live_instruments_per_run

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        max_execute = d.pop("maxExecute")

        max_range_days = d.pop("maxRangeDays")

        max_sweep_cartesian = d.pop("maxSweepCartesian")

        max_import_range_hours = d.pop("maxImportRangeHours")

        max_cex_import_range_hours = d.pop("maxCexImportRangeHours")

        max_concurrent_imports = d.pop("maxConcurrentImports")

        max_datasets = d.pop("maxDatasets")

        max_dataset_bytes = d.pop("maxDatasetBytes")

        max_total_storage_bytes = d.pop("maxTotalStorageBytes")

        max_live_runs = d.pop("maxLiveRuns")

        max_detached_runs = d.pop("maxDetachedRuns")

        sandbox_min_minutes = d.pop("sandboxMinMinutes")

        max_dex_pools = d.pop("maxDexPools")

        live_instrument_wildcard = d.pop("liveInstrumentWildcard")

        max_cex_history_days = d.pop("maxCexHistoryDays", UNSET)

        max_cex_import_instruments_per_month = d.pop("maxCexImportInstrumentsPerMonth", UNSET)

        max_collections = d.pop("maxCollections", UNSET)

        listing_delay_seconds = d.pop("listingDelaySeconds", UNSET)

        max_live_instruments_per_run = d.pop("maxLiveInstrumentsPerRun", UNSET)

        plan = cls(
            id=id,
            max_execute=max_execute,
            max_range_days=max_range_days,
            max_sweep_cartesian=max_sweep_cartesian,
            max_import_range_hours=max_import_range_hours,
            max_cex_import_range_hours=max_cex_import_range_hours,
            max_concurrent_imports=max_concurrent_imports,
            max_datasets=max_datasets,
            max_dataset_bytes=max_dataset_bytes,
            max_total_storage_bytes=max_total_storage_bytes,
            max_live_runs=max_live_runs,
            max_detached_runs=max_detached_runs,
            sandbox_min_minutes=sandbox_min_minutes,
            max_dex_pools=max_dex_pools,
            live_instrument_wildcard=live_instrument_wildcard,
            max_cex_history_days=max_cex_history_days,
            max_cex_import_instruments_per_month=max_cex_import_instruments_per_month,
            max_collections=max_collections,
            listing_delay_seconds=listing_delay_seconds,
            max_live_instruments_per_run=max_live_instruments_per_run,
        )

        plan.additional_properties = d
        return plan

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

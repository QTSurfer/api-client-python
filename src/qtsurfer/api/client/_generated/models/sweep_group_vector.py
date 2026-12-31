from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sweep_group_cell import SweepGroupCell
    from ..models.sweep_group_vector_params import SweepGroupVectorParams


T = TypeVar("T", bound="SweepGroupVector")


@_attrs_define
class SweepGroupVector:
    """One parameter vector, scored over the datasets whose sweep has a result for it. `gridIx` is its position in the
    grid, which is the `runIx` of its run in the sweep of every dataset, or its `vectorIx` there for a group with
    `offsets`.

        Attributes:
            rank (int): Position of the vector in the order `rank` of the response chose.
            grid_ix (int): Deterministic zero-based position of the vector in the grid, stable across datasets and ranks. In
                the sweep of each dataset it is the `runIx` of this vector, or its `vectorIx` for a group with `offsets`.
            params (SweepGroupVectorParams): The parameter values of the vector.
            datasets (int): How many datasets have a result for the vector. Fewer than the datasets of the group while it
                runs, or when the sweep of a dataset ended without reaching the vector.
            entries (int): The datasets where the vector closed at least one trade and did not abort, or with `offsets` the
                runs, one per dataset and offset. A position still open when the data ends, never closed, does not count.
            wins (int): The entries whose `pnlPct` is above zero.
            total_pnl_pct (float): The sum of `pnlPct` over the entries, in percent. A sum of percentages of the funds of
                each run, not a compounded figure.
            aborted (bool): `true` when the run of the vector aborted on any dataset. Such a vector comes after all the
                others in every order.
            by_dataset (list[SweepGroupCell]): The vector's result on each dataset that has one, in the order of `datasets`
                of the response; with `offsets`, one item per dataset and offset, in the order of both.
            runs (int | Unset): How many runs the vector is scored over, one per dataset and offset. Present only for a
                group with `offsets`; without them it is `datasets`.
            win_rate (float | Unset): `wins` over `entries`: the share of datasets where the vector gained. Absent when the
                vector has no entries (`entries: 0`); never `null`. It is not the `winRate` of a sweep row, which is the share
                of one run's trades that won.
            profit_ratio (float | Unset): The sum of the `pnlPct` of the entries above zero over the absolute value of the
                sum of the `pnlPct` of the entries below zero. Absent when no entry lost, which ranks as the best ratio, and
                absent when the vector has no entries (`entries: 0`), which ranks below every vector that has one; never `null`.
    """

    rank: int
    grid_ix: int
    params: SweepGroupVectorParams
    datasets: int
    entries: int
    wins: int
    total_pnl_pct: float
    aborted: bool
    by_dataset: list[SweepGroupCell]
    runs: int | Unset = UNSET
    win_rate: float | Unset = UNSET
    profit_ratio: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rank = self.rank

        grid_ix = self.grid_ix

        params = self.params.to_dict()

        datasets = self.datasets

        entries = self.entries

        wins = self.wins

        total_pnl_pct = self.total_pnl_pct

        aborted = self.aborted

        by_dataset = []
        for by_dataset_item_data in self.by_dataset:
            by_dataset_item = by_dataset_item_data.to_dict()
            by_dataset.append(by_dataset_item)

        runs = self.runs

        win_rate = self.win_rate

        profit_ratio = self.profit_ratio

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rank": rank,
                "gridIx": grid_ix,
                "params": params,
                "datasets": datasets,
                "entries": entries,
                "wins": wins,
                "totalPnlPct": total_pnl_pct,
                "aborted": aborted,
                "byDataset": by_dataset,
            }
        )
        if runs is not UNSET:
            field_dict["runs"] = runs
        if win_rate is not UNSET:
            field_dict["winRate"] = win_rate
        if profit_ratio is not UNSET:
            field_dict["profitRatio"] = profit_ratio

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sweep_group_cell import SweepGroupCell
        from ..models.sweep_group_vector_params import SweepGroupVectorParams

        d = dict(src_dict)
        rank = d.pop("rank")

        grid_ix = d.pop("gridIx")

        params = SweepGroupVectorParams.from_dict(d.pop("params"))

        datasets = d.pop("datasets")

        entries = d.pop("entries")

        wins = d.pop("wins")

        total_pnl_pct = d.pop("totalPnlPct")

        aborted = d.pop("aborted")

        by_dataset = []
        _by_dataset = d.pop("byDataset")
        for by_dataset_item_data in _by_dataset:
            by_dataset_item = SweepGroupCell.from_dict(by_dataset_item_data)

            by_dataset.append(by_dataset_item)

        runs = d.pop("runs", UNSET)

        win_rate = d.pop("winRate", UNSET)

        profit_ratio = d.pop("profitRatio", UNSET)

        sweep_group_vector = cls(
            rank=rank,
            grid_ix=grid_ix,
            params=params,
            datasets=datasets,
            entries=entries,
            wins=wins,
            total_pnl_pct=total_pnl_pct,
            aborted=aborted,
            by_dataset=by_dataset,
            runs=runs,
            win_rate=win_rate,
            profit_ratio=profit_ratio,
        )

        sweep_group_vector.additional_properties = d
        return sweep_group_vector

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

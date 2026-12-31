from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.backtest_kind import BacktestKind
from ..models.backtest_summary_status import BacktestSummaryStatus
from ..models.data_source_type import DataSourceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backtest_summary_links import BacktestSummaryLinks


T = TypeVar("T", bound="BacktestSummary")


@_attrs_define
class BacktestSummary:
    """
    Example:
        {'id': '4GmNN0i9', 'kind': 'backtest', 'strategyId': '5f0c2f6e', 'createdAt': '2026-12-22T10:15:04.512Z',
            'status': 'Completed', 'exchangeId': 'binance', 'type': 'ticker', 'instrument': 'BTC/USDT', 'from':
            '2026-12-01T00:00:00Z', 'to': '2026-12-08T00:00:00Z', '_links': {'result': {'href':
            '/v1/backtest/binance/ticker/execute/4GmNN0i9'}}}

    Attributes:
        id (str): The `jobId`, `sweepId` or `groupId` the submit answered.
        kind (BacktestKind): What was submitted: `backtest`, one run (`execute`); `sweep`, a parameter sweep
            (`executeSweep`), walk-forward included; `group`, a sweep over several datasets (`executeSweepGroup`).
        strategy_id (str):
        created_at (datetime.datetime): When it was submitted.
        status (BacktestSummaryStatus): How it stands now. A sweep or a group that is running is `Started`, and one that
            ended `PARTIAL` or `CANCELLED` is `Aborted`.
        exchange_id (str): The exchange of the data, `user` for your own datasets. Example: binance.
        type_ (DataSourceType): Managed exchange data sources available for backtesting.

            * `ticker` — trades. Can be prepared, executed and swept.
            * `kline` — aggregated bars (candlesticks). Can be prepared, executed and swept. A run reads
              bars of the `cadence` the data was prepared at: you choose the bar width when you prepare,
              and the strategy does not fix it. See `PrepareRequest.cadence` for the accepted values.
            * `funding` — funding rates. Can be **prepared but not executed or swept yet**: a `funding`
              request to `execute` or `executeSweep` is rejected with `400` before anything is queued,
              and the message names the sources that can be run.
             Example: ticker.
        field_links (BacktestSummaryLinks):
        instrument (str | Unset): The instrument it ran on. Absent for a group, which runs over several datasets.
            Example: BTC/USDT.
        from_ (datetime.datetime | Unset): The start of its data. Absent for a group.
        to (datetime.datetime | Unset): The end of its data. Absent for a group.
        datasets (int | Unset): How many datasets a group runs over. Present only for a group.
    """

    id: str
    kind: BacktestKind
    strategy_id: str
    created_at: datetime.datetime
    status: BacktestSummaryStatus
    exchange_id: str
    type_: DataSourceType
    field_links: BacktestSummaryLinks
    instrument: str | Unset = UNSET
    from_: datetime.datetime | Unset = UNSET
    to: datetime.datetime | Unset = UNSET
    datasets: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind.value

        strategy_id = self.strategy_id

        created_at = self.created_at.isoformat()

        status = self.status.value

        exchange_id = self.exchange_id

        type_ = self.type_.value

        field_links = self.field_links.to_dict()

        instrument = self.instrument

        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        datasets = self.datasets

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "strategyId": strategy_id,
                "createdAt": created_at,
                "status": status,
                "exchangeId": exchange_id,
                "type": type_,
                "_links": field_links,
            }
        )
        if instrument is not UNSET:
            field_dict["instrument"] = instrument
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if datasets is not UNSET:
            field_dict["datasets"] = datasets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.backtest_summary_links import BacktestSummaryLinks

        d = dict(src_dict)
        id = d.pop("id")

        kind = BacktestKind(d.pop("kind"))

        strategy_id = d.pop("strategyId")

        created_at = isoparse(d.pop("createdAt"))

        status = BacktestSummaryStatus(d.pop("status"))

        exchange_id = d.pop("exchangeId")

        type_ = DataSourceType(d.pop("type"))

        field_links = BacktestSummaryLinks.from_dict(d.pop("_links"))

        instrument = d.pop("instrument", UNSET)

        _from_ = d.pop("from", UNSET)
        from_: datetime.datetime | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = isoparse(_from_)

        _to = d.pop("to", UNSET)
        to: datetime.datetime | Unset
        if isinstance(_to, Unset):
            to = UNSET
        else:
            to = isoparse(_to)

        datasets = d.pop("datasets", UNSET)

        backtest_summary = cls(
            id=id,
            kind=kind,
            strategy_id=strategy_id,
            created_at=created_at,
            status=status,
            exchange_id=exchange_id,
            type_=type_,
            field_links=field_links,
            instrument=instrument,
            from_=from_,
            to=to,
            datasets=datasets,
        )

        backtest_summary.additional_properties = d
        return backtest_summary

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

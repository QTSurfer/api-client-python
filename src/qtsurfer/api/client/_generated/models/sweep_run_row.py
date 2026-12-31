from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.equity_curve_result import EquityCurveResult
    from ..models.sweep_across_offsets import SweepAcrossOffsets
    from ..models.sweep_offset_row import SweepOffsetRow
    from ..models.sweep_run_row_params import SweepRunRowParams
    from ..models.sweep_run_row_refused_orders_item import SweepRunRowRefusedOrdersItem


T = TypeVar("T", bound="SweepRunRow")


@_attrs_define
class SweepRunRow:
    """One run of a sweep. In the `robust` view of a sweep submitted with `offsets`, an entry stands for a parameter vector
    instead: its figures, `runIx`, `offset` and `attachedAt` are those of the vector's worst offset (`aborted` and
    `belowTradeFloor` are true when any of its offsets has them), and `byOffset` holds the vector at every offset.

        Attributes:
            run_ix (int): Deterministic zero-based expansion index, stable across shards and ranking. In a sweep submitted
                with `offsets` it is `offsetIx × gridSize + vectorIx`, where `offsetIx` is the position of the run's offset in
                the sweep's `offsets`, from zero.
            params (SweepRunRowParams):
            sharpe (float):
            sortino (float):
            pnl (float): Absolute net PnL in the output currency.
            pnl_pct (float): Same units as `pnlTotalPercent` on the single-run result — percent (0-100 scale).
            cagr (float): Same units as `cagr` on the single-run result — a ratio, not a percent.
            max_dd_pct (float): Same units as `maxDrawdownPercent` on the single-run result — percent (0-100 scale).
            trades (int):
            win_rate (float): Same units as `winRate` on the single-run result — a fraction, 0.0-1.0 (a rate, not a
                percent).
            below_trade_floor (bool): On an entry of the `robust` view, `true` when the vector is below the trade floor at
                any of its offsets.
            aborted (bool): On an entry of the `robust` view, `true` when the vector aborted at any of its offsets.
            runtime_ms (int):
            rank (int | Unset): Present only in the `ranked` view.
            offset (str | Unset): The offset the run attached at, in one spelling (`1h30m` for `90m`, a date-time in UTC).
                Present only in a sweep submitted with `offsets`.
            attached_at (int | Unset): The instant `offset` resolved to, epoch milliseconds: the first data point the
                strategy saw is the first at or after it. Present with `offset`, once the data of that offset has been read.
            vector_ix (int | Unset): Position of the entry's parameter vector in the grid, `runIx` modulo `gridSize`: the
                same vector has the same `vectorIx` at every offset. Present only on the entries of the `robust` view.
            offsets_done (int | Unset): How many offsets this vector has a result for so far, at most the number of
                `offsets`. Present only on the entries of the `robust` view.
            complete (bool | Unset): `true` when the vector has a result at every offset. A vector that is not complete is
                ranked on the offsets finished so far, after the complete ones, and can move when the rest arrive. Present only
                on the entries of the `robust` view.
            across_offsets (SweepAcrossOffsets | Unset): What one parameter vector did across the offsets it has a result
                for. The offsets of a sweep read the same data from different moments, so `totalPnlPct` is a figure to compare
                vectors with, not the return of a portfolio.
            by_offset (list[SweepOffsetRow] | Unset): The vector's result at each offset it has finished, in the order of
                `offsets`. Present only on the entries of the `robust` view.
            plateau_score (float | Unset): The objective of the worst run in this point's immediate neighbourhood — how well
                the region around it holds up, not how well it scored itself. Present only in the `ranked` view when plateau
                ranking applied. Always read together with `neighbourCount`.
            neighbour_count (int | Unset): How many neighbouring parameter points backed the `plateauScore`. Zero means the
                point had no neighbours in the grid, so its score is unevidenced rather than confirmed — the value alone cannot
                be distinguished from a genuinely robust one.
            deflated_sharpe (float | Unset): Probability that this run's Sharpe reflects real edge rather than the best draw
                from however many parameter vectors were tried. Above ~0.95 the result survives the multiple-testing correction;
                near 0.5 or below it is indistinguishable from the best of a pile of coin flips. Absent on aborted runs, on
                sweeps with too few trials to establish any dispersion to deflate against, on runs with fewer than 3 period
                returns, and on a degenerate (near-constant) return series — all cases where the underlying statistic isn't
                meaningfully computable, rather than genuinely zero. A present value is the computed probability, however small.
            gross_profit (float | Unset): Sum of the PnL of the winning trades (PnL above zero).
            gross_loss (float | Unset): Sum of the PnL of every other trade, as a positive amount. A trade of zero counts as
                a loss of nothing.
            average_win (float | Unset): `grossProfit` over the winning trades. Absent when no trade won.
            average_loss (float | Unset): `grossLoss` over the losing trades, trades of zero included. Absent when no trade
                lost.
            payoff_ratio (float | Unset): `averageWin` over `averageLoss`. Absent when either is absent or `grossLoss` is 0.
            profit_factor (float | Unset): `grossProfit` over `grossLoss`; 0 when every trade lost. Absent when `grossLoss`
                is 0 (nothing was lost).
            expectancy (float | Unset): Average PnL per trade: `grossProfit` minus `grossLoss`, over the trades. Absent when
                there is no trade.
            recovery_factor (float | Unset): `pnl` over `the maximum absolute drawdown`. Absent when the equity never fell.
            refused_orders (list[SweepRunRowRefusedOrdersItem] | Unset): The orders the simulated venue refused during this
                run, one entry per reason. Present only when it refused some: a vector with no trades whose row carries no
                `refusedOrders` chose not to trade, and one that carries it had its orders refused (an `amm` buy at a price the
                pool does not admit, for one). A refused order trades nothing and pays no fee here.
            equity_curve (EquityCurveResult | Unset): An equity curve, shaped per `meta.outMode`: `points` when `ARRAY`,
                `timestamps` + `equities` (parallel arrays) when `SHORT`. Used identically wherever a curve is returned — a
                plain backtest's inline `equityCurve`, a sweep row's `equityCurve` and a live paper account's curve (`GET
                /live/{runId}/paper/equity`) are the same type. `url` is present *instead of* any points when the curve is
                served by pointer rather than inline (a sweep row's top-N winners only): `GET` it separately to fetch this exact
                same shape with the points populated.
    """

    run_ix: int
    params: SweepRunRowParams
    sharpe: float
    sortino: float
    pnl: float
    pnl_pct: float
    cagr: float
    max_dd_pct: float
    trades: int
    win_rate: float
    below_trade_floor: bool
    aborted: bool
    runtime_ms: int
    rank: int | Unset = UNSET
    offset: str | Unset = UNSET
    attached_at: int | Unset = UNSET
    vector_ix: int | Unset = UNSET
    offsets_done: int | Unset = UNSET
    complete: bool | Unset = UNSET
    across_offsets: SweepAcrossOffsets | Unset = UNSET
    by_offset: list[SweepOffsetRow] | Unset = UNSET
    plateau_score: float | Unset = UNSET
    neighbour_count: int | Unset = UNSET
    deflated_sharpe: float | Unset = UNSET
    gross_profit: float | Unset = UNSET
    gross_loss: float | Unset = UNSET
    average_win: float | Unset = UNSET
    average_loss: float | Unset = UNSET
    payoff_ratio: float | Unset = UNSET
    profit_factor: float | Unset = UNSET
    expectancy: float | Unset = UNSET
    recovery_factor: float | Unset = UNSET
    refused_orders: list[SweepRunRowRefusedOrdersItem] | Unset = UNSET
    equity_curve: EquityCurveResult | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        run_ix = self.run_ix

        params = self.params.to_dict()

        sharpe = self.sharpe

        sortino = self.sortino

        pnl = self.pnl

        pnl_pct = self.pnl_pct

        cagr = self.cagr

        max_dd_pct = self.max_dd_pct

        trades = self.trades

        win_rate = self.win_rate

        below_trade_floor = self.below_trade_floor

        aborted = self.aborted

        runtime_ms = self.runtime_ms

        rank = self.rank

        offset = self.offset

        attached_at = self.attached_at

        vector_ix = self.vector_ix

        offsets_done = self.offsets_done

        complete = self.complete

        across_offsets: dict[str, Any] | Unset = UNSET
        if not isinstance(self.across_offsets, Unset):
            across_offsets = self.across_offsets.to_dict()

        by_offset: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.by_offset, Unset):
            by_offset = []
            for by_offset_item_data in self.by_offset:
                by_offset_item = by_offset_item_data.to_dict()
                by_offset.append(by_offset_item)

        plateau_score = self.plateau_score

        neighbour_count = self.neighbour_count

        deflated_sharpe = self.deflated_sharpe

        gross_profit = self.gross_profit

        gross_loss = self.gross_loss

        average_win = self.average_win

        average_loss = self.average_loss

        payoff_ratio = self.payoff_ratio

        profit_factor = self.profit_factor

        expectancy = self.expectancy

        recovery_factor = self.recovery_factor

        refused_orders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.refused_orders, Unset):
            refused_orders = []
            for refused_orders_item_data in self.refused_orders:
                refused_orders_item = refused_orders_item_data.to_dict()
                refused_orders.append(refused_orders_item)

        equity_curve: dict[str, Any] | Unset = UNSET
        if not isinstance(self.equity_curve, Unset):
            equity_curve = self.equity_curve.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "runIx": run_ix,
                "params": params,
                "sharpe": sharpe,
                "sortino": sortino,
                "pnl": pnl,
                "pnlPct": pnl_pct,
                "cagr": cagr,
                "maxDdPct": max_dd_pct,
                "trades": trades,
                "winRate": win_rate,
                "belowTradeFloor": below_trade_floor,
                "aborted": aborted,
                "runtimeMs": runtime_ms,
            }
        )
        if rank is not UNSET:
            field_dict["rank"] = rank
        if offset is not UNSET:
            field_dict["offset"] = offset
        if attached_at is not UNSET:
            field_dict["attachedAt"] = attached_at
        if vector_ix is not UNSET:
            field_dict["vectorIx"] = vector_ix
        if offsets_done is not UNSET:
            field_dict["offsetsDone"] = offsets_done
        if complete is not UNSET:
            field_dict["complete"] = complete
        if across_offsets is not UNSET:
            field_dict["acrossOffsets"] = across_offsets
        if by_offset is not UNSET:
            field_dict["byOffset"] = by_offset
        if plateau_score is not UNSET:
            field_dict["plateauScore"] = plateau_score
        if neighbour_count is not UNSET:
            field_dict["neighbourCount"] = neighbour_count
        if deflated_sharpe is not UNSET:
            field_dict["deflatedSharpe"] = deflated_sharpe
        if gross_profit is not UNSET:
            field_dict["grossProfit"] = gross_profit
        if gross_loss is not UNSET:
            field_dict["grossLoss"] = gross_loss
        if average_win is not UNSET:
            field_dict["averageWin"] = average_win
        if average_loss is not UNSET:
            field_dict["averageLoss"] = average_loss
        if payoff_ratio is not UNSET:
            field_dict["payoffRatio"] = payoff_ratio
        if profit_factor is not UNSET:
            field_dict["profitFactor"] = profit_factor
        if expectancy is not UNSET:
            field_dict["expectancy"] = expectancy
        if recovery_factor is not UNSET:
            field_dict["recoveryFactor"] = recovery_factor
        if refused_orders is not UNSET:
            field_dict["refusedOrders"] = refused_orders
        if equity_curve is not UNSET:
            field_dict["equityCurve"] = equity_curve

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.equity_curve_result import EquityCurveResult
        from ..models.sweep_across_offsets import SweepAcrossOffsets
        from ..models.sweep_offset_row import SweepOffsetRow
        from ..models.sweep_run_row_params import SweepRunRowParams
        from ..models.sweep_run_row_refused_orders_item import SweepRunRowRefusedOrdersItem

        d = dict(src_dict)
        run_ix = d.pop("runIx")

        params = SweepRunRowParams.from_dict(d.pop("params"))

        sharpe = d.pop("sharpe")

        sortino = d.pop("sortino")

        pnl = d.pop("pnl")

        pnl_pct = d.pop("pnlPct")

        cagr = d.pop("cagr")

        max_dd_pct = d.pop("maxDdPct")

        trades = d.pop("trades")

        win_rate = d.pop("winRate")

        below_trade_floor = d.pop("belowTradeFloor")

        aborted = d.pop("aborted")

        runtime_ms = d.pop("runtimeMs")

        rank = d.pop("rank", UNSET)

        offset = d.pop("offset", UNSET)

        attached_at = d.pop("attachedAt", UNSET)

        vector_ix = d.pop("vectorIx", UNSET)

        offsets_done = d.pop("offsetsDone", UNSET)

        complete = d.pop("complete", UNSET)

        _across_offsets = d.pop("acrossOffsets", UNSET)
        across_offsets: SweepAcrossOffsets | Unset
        if isinstance(_across_offsets, Unset):
            across_offsets = UNSET
        else:
            across_offsets = SweepAcrossOffsets.from_dict(_across_offsets)

        _by_offset = d.pop("byOffset", UNSET)
        by_offset: list[SweepOffsetRow] | Unset = UNSET
        if _by_offset is not UNSET:
            by_offset = []
            for by_offset_item_data in _by_offset:
                by_offset_item = SweepOffsetRow.from_dict(by_offset_item_data)

                by_offset.append(by_offset_item)

        plateau_score = d.pop("plateauScore", UNSET)

        neighbour_count = d.pop("neighbourCount", UNSET)

        deflated_sharpe = d.pop("deflatedSharpe", UNSET)

        gross_profit = d.pop("grossProfit", UNSET)

        gross_loss = d.pop("grossLoss", UNSET)

        average_win = d.pop("averageWin", UNSET)

        average_loss = d.pop("averageLoss", UNSET)

        payoff_ratio = d.pop("payoffRatio", UNSET)

        profit_factor = d.pop("profitFactor", UNSET)

        expectancy = d.pop("expectancy", UNSET)

        recovery_factor = d.pop("recoveryFactor", UNSET)

        _refused_orders = d.pop("refusedOrders", UNSET)
        refused_orders: list[SweepRunRowRefusedOrdersItem] | Unset = UNSET
        if _refused_orders is not UNSET:
            refused_orders = []
            for refused_orders_item_data in _refused_orders:
                refused_orders_item = SweepRunRowRefusedOrdersItem.from_dict(refused_orders_item_data)

                refused_orders.append(refused_orders_item)

        _equity_curve = d.pop("equityCurve", UNSET)
        equity_curve: EquityCurveResult | Unset
        if isinstance(_equity_curve, Unset):
            equity_curve = UNSET
        else:
            equity_curve = EquityCurveResult.from_dict(_equity_curve)

        sweep_run_row = cls(
            run_ix=run_ix,
            params=params,
            sharpe=sharpe,
            sortino=sortino,
            pnl=pnl,
            pnl_pct=pnl_pct,
            cagr=cagr,
            max_dd_pct=max_dd_pct,
            trades=trades,
            win_rate=win_rate,
            below_trade_floor=below_trade_floor,
            aborted=aborted,
            runtime_ms=runtime_ms,
            rank=rank,
            offset=offset,
            attached_at=attached_at,
            vector_ix=vector_ix,
            offsets_done=offsets_done,
            complete=complete,
            across_offsets=across_offsets,
            by_offset=by_offset,
            plateau_score=plateau_score,
            neighbour_count=neighbour_count,
            deflated_sharpe=deflated_sharpe,
            gross_profit=gross_profit,
            gross_loss=gross_loss,
            average_win=average_win,
            average_loss=average_loss,
            payoff_ratio=payoff_ratio,
            profit_factor=profit_factor,
            expectancy=expectancy,
            recovery_factor=recovery_factor,
            refused_orders=refused_orders,
            equity_curve=equity_curve,
        )

        sweep_run_row.additional_properties = d
        return sweep_run_row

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

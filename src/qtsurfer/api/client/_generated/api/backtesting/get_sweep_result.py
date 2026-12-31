from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_source_type import DataSourceType
from ...models.execute_sweep_result import ExecuteSweepResult
from ...models.get_sweep_result_objective import GetSweepResultObjective
from ...models.get_sweep_result_order import GetSweepResultOrder
from ...models.get_sweep_result_ranking import GetSweepResultRanking
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    exchange_id: str,
    type_: DataSourceType,
    request_id: str,
    sweep_id: str,
    *,
    objective: GetSweepResultObjective | Unset = UNSET,
    order: GetSweepResultOrder | Unset = GetSweepResultOrder.RANKED,
    ranking: GetSweepResultRanking | Unset = GetSweepResultRanking.PLATEAU,
    offset: str | Unset = UNSET,
    rank: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_objective: str | Unset = UNSET
    if not isinstance(objective, Unset):
        json_objective = objective.value

    params["objective"] = json_objective

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order.value

    params["order"] = json_order

    json_ranking: str | Unset = UNSET
    if not isinstance(ranking, Unset):
        json_ranking = ranking.value

    params["ranking"] = json_ranking

    params["offset"] = offset

    params["rank"] = rank

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/backtest/{exchange_id}/{type_}/executeSweep/{request_id}/{sweep_id}".format(
            exchange_id=quote(str(exchange_id), safe=""),
            type_=quote(str(type_), safe=""),
            request_id=quote(str(request_id), safe=""),
            sweep_id=quote(str(sweep_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ExecuteSweepResult | InsufficientScopeError | ResponseError | None:
    if response.status_code == 200:
        response_200 = ExecuteSweepResult.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ResponseError.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = InsufficientScopeError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ResponseError.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ExecuteSweepResult | InsufficientScopeError | ResponseError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    exchange_id: str,
    type_: DataSourceType,
    request_id: str,
    sweep_id: str,
    *,
    client: AuthenticatedClient,
    objective: GetSweepResultObjective | Unset = UNSET,
    order: GetSweepResultOrder | Unset = GetSweepResultOrder.RANKED,
    ranking: GetSweepResultRanking | Unset = GetSweepResultRanking.PLATEAU,
    offset: str | Unset = UNSET,
    rank: str | Unset = UNSET,
) -> Response[ExecuteSweepResult | InsufficientScopeError | ResponseError]:
    """Get sweep progress and results

     Returns incremental sweep progress. The default `ranked` view sorts and may truncate the
    display leaderboard. `order=natural` returns every available row, untruncated, ordered by
    deterministic `runIx`; use that view when materialising durable trial rows.

    The `ranked` view is ordered by **plateau score** by default, not by the raw objective. A
    plateau score is the objective of the worst run in a parameter point's immediate
    neighbourhood, so a point scores well only if the region around it also does — the highest
    raw score is frequently a spike that does not survive the parameters moving slightly. Pass
    `ranking=raw` for the unadjusted objective order.

    Rows in the `ranked` view carry `plateauScore` and `neighbourCount` when plateau ranking
    applied. Read them together: `neighbourCount: 0` means the point had no neighbours to
    compare against, so its plateau score is unevidenced rather than confirmed. Sweeps
    submitted before plateau ranking existed have no stored parameter grid to rebuild a
    neighbourhood from and are always ranked raw; the response's `ranking` field says which
    ordering was actually used.

    A sweep submitted with `walkForward` answers in a different shape, and the `walkForward`
    field on the response is what tells the two apart — it appears as soon as the sweep is
    accepted, before any fold has finished, so it is safe to branch on while polling. There
    the leaderboard is one row per completed fold: that fold's winner as it scored
    **out-of-sample**, with `runIx` carrying the fold index rather than a grid position. The
    in-sample runs behind those winners are not retained — they are an optimization's working
    set, and only the winner survives its fold. `ranking` is always `raw` and no plateau, DSR
    or PBO figure is reported: the out-of-sample scores are already the honest number, and
    layering a certification computed over F observations on top of them would overstate what
    was measured.

    A sweep submitted with `offsets` ranks parameter vectors, not runs, and the `view` field on
    the response says which view it is. The default, `robust`, has one leaderboard entry per
    vector. The entry's own fields are the vector's **worst offset**: the offset where it scored
    worst on the objective, which for `maxdd` is the one with the highest drawdown. `byOffset`
    holds its row at every offset. A vector that holds up at one attach and breaks at another is
    read at the one where it breaks. Entries come in three groups, each ordered by `ranking` over
    the worst-offset rows: vectors finished at every offset, then vectors still missing an
    offset (`complete: false`), then vectors with an aborted run at any offset. A value that is
    not a number counts as the worst. `aborted` and `belowTradeFloor` on an entry are `true`
    when any of its offsets has them. `leaderboardSize` and `truncated` count vectors. Pass
    `offset` to read the sweep at one of its offsets alone (`view: offset`), as a sweep
    submitted with only that `offset` reads. `order=natural` stays flat: one row per run in
    `runIx` order, each row carrying its `offset`.

    `rank` orders the `robust` view by what each vector did **across** its offsets instead of by
    its worst one: the offsets where it gained, and how much, with the metrics and the rules a
    group applies across datasets. The three groups of entries stay. Each entry then carries
    those figures in `acrossOffsets`; its own fields are still the row of its worst offset.

    Args:
        exchange_id (str):  Example: binance.
        type_ (DataSourceType): Managed exchange data sources available for backtesting.

            * `ticker` — trades. Can be prepared, executed and swept.
            * `kline` — aggregated bars (candlesticks). Can be prepared, executed and swept. A run
            reads
              bars of the `cadence` the data was prepared at: you choose the bar width when you
            prepare,
              and the strategy does not fix it. See `PrepareRequest.cadence` for the accepted values.
            * `funding` — funding rates. Can be **prepared but not executed or swept yet**: a
            `funding`
              request to `execute` or `executeSweep` is rejected with `400` before anything is queued,
              and the message names the sources that can be run.
             Example: ticker.
        request_id (str):
        sweep_id (str):
        objective (GetSweepResultObjective | Unset):
        order (GetSweepResultOrder | Unset):  Default: GetSweepResultOrder.RANKED.
        ranking (GetSweepResultRanking | Unset):  Default: GetSweepResultRanking.PLATEAU.
        offset (str | Unset):
        rank (str | Unset):  Example: winRate,totalPnlPct,profitRatio.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExecuteSweepResult | InsufficientScopeError | ResponseError]
    """

    kwargs = _get_kwargs(
        exchange_id=exchange_id,
        type_=type_,
        request_id=request_id,
        sweep_id=sweep_id,
        objective=objective,
        order=order,
        ranking=ranking,
        offset=offset,
        rank=rank,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    exchange_id: str,
    type_: DataSourceType,
    request_id: str,
    sweep_id: str,
    *,
    client: AuthenticatedClient,
    objective: GetSweepResultObjective | Unset = UNSET,
    order: GetSweepResultOrder | Unset = GetSweepResultOrder.RANKED,
    ranking: GetSweepResultRanking | Unset = GetSweepResultRanking.PLATEAU,
    offset: str | Unset = UNSET,
    rank: str | Unset = UNSET,
) -> ExecuteSweepResult | InsufficientScopeError | ResponseError | None:
    """Get sweep progress and results

     Returns incremental sweep progress. The default `ranked` view sorts and may truncate the
    display leaderboard. `order=natural` returns every available row, untruncated, ordered by
    deterministic `runIx`; use that view when materialising durable trial rows.

    The `ranked` view is ordered by **plateau score** by default, not by the raw objective. A
    plateau score is the objective of the worst run in a parameter point's immediate
    neighbourhood, so a point scores well only if the region around it also does — the highest
    raw score is frequently a spike that does not survive the parameters moving slightly. Pass
    `ranking=raw` for the unadjusted objective order.

    Rows in the `ranked` view carry `plateauScore` and `neighbourCount` when plateau ranking
    applied. Read them together: `neighbourCount: 0` means the point had no neighbours to
    compare against, so its plateau score is unevidenced rather than confirmed. Sweeps
    submitted before plateau ranking existed have no stored parameter grid to rebuild a
    neighbourhood from and are always ranked raw; the response's `ranking` field says which
    ordering was actually used.

    A sweep submitted with `walkForward` answers in a different shape, and the `walkForward`
    field on the response is what tells the two apart — it appears as soon as the sweep is
    accepted, before any fold has finished, so it is safe to branch on while polling. There
    the leaderboard is one row per completed fold: that fold's winner as it scored
    **out-of-sample**, with `runIx` carrying the fold index rather than a grid position. The
    in-sample runs behind those winners are not retained — they are an optimization's working
    set, and only the winner survives its fold. `ranking` is always `raw` and no plateau, DSR
    or PBO figure is reported: the out-of-sample scores are already the honest number, and
    layering a certification computed over F observations on top of them would overstate what
    was measured.

    A sweep submitted with `offsets` ranks parameter vectors, not runs, and the `view` field on
    the response says which view it is. The default, `robust`, has one leaderboard entry per
    vector. The entry's own fields are the vector's **worst offset**: the offset where it scored
    worst on the objective, which for `maxdd` is the one with the highest drawdown. `byOffset`
    holds its row at every offset. A vector that holds up at one attach and breaks at another is
    read at the one where it breaks. Entries come in three groups, each ordered by `ranking` over
    the worst-offset rows: vectors finished at every offset, then vectors still missing an
    offset (`complete: false`), then vectors with an aborted run at any offset. A value that is
    not a number counts as the worst. `aborted` and `belowTradeFloor` on an entry are `true`
    when any of its offsets has them. `leaderboardSize` and `truncated` count vectors. Pass
    `offset` to read the sweep at one of its offsets alone (`view: offset`), as a sweep
    submitted with only that `offset` reads. `order=natural` stays flat: one row per run in
    `runIx` order, each row carrying its `offset`.

    `rank` orders the `robust` view by what each vector did **across** its offsets instead of by
    its worst one: the offsets where it gained, and how much, with the metrics and the rules a
    group applies across datasets. The three groups of entries stay. Each entry then carries
    those figures in `acrossOffsets`; its own fields are still the row of its worst offset.

    Args:
        exchange_id (str):  Example: binance.
        type_ (DataSourceType): Managed exchange data sources available for backtesting.

            * `ticker` — trades. Can be prepared, executed and swept.
            * `kline` — aggregated bars (candlesticks). Can be prepared, executed and swept. A run
            reads
              bars of the `cadence` the data was prepared at: you choose the bar width when you
            prepare,
              and the strategy does not fix it. See `PrepareRequest.cadence` for the accepted values.
            * `funding` — funding rates. Can be **prepared but not executed or swept yet**: a
            `funding`
              request to `execute` or `executeSweep` is rejected with `400` before anything is queued,
              and the message names the sources that can be run.
             Example: ticker.
        request_id (str):
        sweep_id (str):
        objective (GetSweepResultObjective | Unset):
        order (GetSweepResultOrder | Unset):  Default: GetSweepResultOrder.RANKED.
        ranking (GetSweepResultRanking | Unset):  Default: GetSweepResultRanking.PLATEAU.
        offset (str | Unset):
        rank (str | Unset):  Example: winRate,totalPnlPct,profitRatio.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExecuteSweepResult | InsufficientScopeError | ResponseError
    """

    return sync_detailed(
        exchange_id=exchange_id,
        type_=type_,
        request_id=request_id,
        sweep_id=sweep_id,
        client=client,
        objective=objective,
        order=order,
        ranking=ranking,
        offset=offset,
        rank=rank,
    ).parsed


async def asyncio_detailed(
    exchange_id: str,
    type_: DataSourceType,
    request_id: str,
    sweep_id: str,
    *,
    client: AuthenticatedClient,
    objective: GetSweepResultObjective | Unset = UNSET,
    order: GetSweepResultOrder | Unset = GetSweepResultOrder.RANKED,
    ranking: GetSweepResultRanking | Unset = GetSweepResultRanking.PLATEAU,
    offset: str | Unset = UNSET,
    rank: str | Unset = UNSET,
) -> Response[ExecuteSweepResult | InsufficientScopeError | ResponseError]:
    """Get sweep progress and results

     Returns incremental sweep progress. The default `ranked` view sorts and may truncate the
    display leaderboard. `order=natural` returns every available row, untruncated, ordered by
    deterministic `runIx`; use that view when materialising durable trial rows.

    The `ranked` view is ordered by **plateau score** by default, not by the raw objective. A
    plateau score is the objective of the worst run in a parameter point's immediate
    neighbourhood, so a point scores well only if the region around it also does — the highest
    raw score is frequently a spike that does not survive the parameters moving slightly. Pass
    `ranking=raw` for the unadjusted objective order.

    Rows in the `ranked` view carry `plateauScore` and `neighbourCount` when plateau ranking
    applied. Read them together: `neighbourCount: 0` means the point had no neighbours to
    compare against, so its plateau score is unevidenced rather than confirmed. Sweeps
    submitted before plateau ranking existed have no stored parameter grid to rebuild a
    neighbourhood from and are always ranked raw; the response's `ranking` field says which
    ordering was actually used.

    A sweep submitted with `walkForward` answers in a different shape, and the `walkForward`
    field on the response is what tells the two apart — it appears as soon as the sweep is
    accepted, before any fold has finished, so it is safe to branch on while polling. There
    the leaderboard is one row per completed fold: that fold's winner as it scored
    **out-of-sample**, with `runIx` carrying the fold index rather than a grid position. The
    in-sample runs behind those winners are not retained — they are an optimization's working
    set, and only the winner survives its fold. `ranking` is always `raw` and no plateau, DSR
    or PBO figure is reported: the out-of-sample scores are already the honest number, and
    layering a certification computed over F observations on top of them would overstate what
    was measured.

    A sweep submitted with `offsets` ranks parameter vectors, not runs, and the `view` field on
    the response says which view it is. The default, `robust`, has one leaderboard entry per
    vector. The entry's own fields are the vector's **worst offset**: the offset where it scored
    worst on the objective, which for `maxdd` is the one with the highest drawdown. `byOffset`
    holds its row at every offset. A vector that holds up at one attach and breaks at another is
    read at the one where it breaks. Entries come in three groups, each ordered by `ranking` over
    the worst-offset rows: vectors finished at every offset, then vectors still missing an
    offset (`complete: false`), then vectors with an aborted run at any offset. A value that is
    not a number counts as the worst. `aborted` and `belowTradeFloor` on an entry are `true`
    when any of its offsets has them. `leaderboardSize` and `truncated` count vectors. Pass
    `offset` to read the sweep at one of its offsets alone (`view: offset`), as a sweep
    submitted with only that `offset` reads. `order=natural` stays flat: one row per run in
    `runIx` order, each row carrying its `offset`.

    `rank` orders the `robust` view by what each vector did **across** its offsets instead of by
    its worst one: the offsets where it gained, and how much, with the metrics and the rules a
    group applies across datasets. The three groups of entries stay. Each entry then carries
    those figures in `acrossOffsets`; its own fields are still the row of its worst offset.

    Args:
        exchange_id (str):  Example: binance.
        type_ (DataSourceType): Managed exchange data sources available for backtesting.

            * `ticker` — trades. Can be prepared, executed and swept.
            * `kline` — aggregated bars (candlesticks). Can be prepared, executed and swept. A run
            reads
              bars of the `cadence` the data was prepared at: you choose the bar width when you
            prepare,
              and the strategy does not fix it. See `PrepareRequest.cadence` for the accepted values.
            * `funding` — funding rates. Can be **prepared but not executed or swept yet**: a
            `funding`
              request to `execute` or `executeSweep` is rejected with `400` before anything is queued,
              and the message names the sources that can be run.
             Example: ticker.
        request_id (str):
        sweep_id (str):
        objective (GetSweepResultObjective | Unset):
        order (GetSweepResultOrder | Unset):  Default: GetSweepResultOrder.RANKED.
        ranking (GetSweepResultRanking | Unset):  Default: GetSweepResultRanking.PLATEAU.
        offset (str | Unset):
        rank (str | Unset):  Example: winRate,totalPnlPct,profitRatio.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExecuteSweepResult | InsufficientScopeError | ResponseError]
    """

    kwargs = _get_kwargs(
        exchange_id=exchange_id,
        type_=type_,
        request_id=request_id,
        sweep_id=sweep_id,
        objective=objective,
        order=order,
        ranking=ranking,
        offset=offset,
        rank=rank,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    exchange_id: str,
    type_: DataSourceType,
    request_id: str,
    sweep_id: str,
    *,
    client: AuthenticatedClient,
    objective: GetSweepResultObjective | Unset = UNSET,
    order: GetSweepResultOrder | Unset = GetSweepResultOrder.RANKED,
    ranking: GetSweepResultRanking | Unset = GetSweepResultRanking.PLATEAU,
    offset: str | Unset = UNSET,
    rank: str | Unset = UNSET,
) -> ExecuteSweepResult | InsufficientScopeError | ResponseError | None:
    """Get sweep progress and results

     Returns incremental sweep progress. The default `ranked` view sorts and may truncate the
    display leaderboard. `order=natural` returns every available row, untruncated, ordered by
    deterministic `runIx`; use that view when materialising durable trial rows.

    The `ranked` view is ordered by **plateau score** by default, not by the raw objective. A
    plateau score is the objective of the worst run in a parameter point's immediate
    neighbourhood, so a point scores well only if the region around it also does — the highest
    raw score is frequently a spike that does not survive the parameters moving slightly. Pass
    `ranking=raw` for the unadjusted objective order.

    Rows in the `ranked` view carry `plateauScore` and `neighbourCount` when plateau ranking
    applied. Read them together: `neighbourCount: 0` means the point had no neighbours to
    compare against, so its plateau score is unevidenced rather than confirmed. Sweeps
    submitted before plateau ranking existed have no stored parameter grid to rebuild a
    neighbourhood from and are always ranked raw; the response's `ranking` field says which
    ordering was actually used.

    A sweep submitted with `walkForward` answers in a different shape, and the `walkForward`
    field on the response is what tells the two apart — it appears as soon as the sweep is
    accepted, before any fold has finished, so it is safe to branch on while polling. There
    the leaderboard is one row per completed fold: that fold's winner as it scored
    **out-of-sample**, with `runIx` carrying the fold index rather than a grid position. The
    in-sample runs behind those winners are not retained — they are an optimization's working
    set, and only the winner survives its fold. `ranking` is always `raw` and no plateau, DSR
    or PBO figure is reported: the out-of-sample scores are already the honest number, and
    layering a certification computed over F observations on top of them would overstate what
    was measured.

    A sweep submitted with `offsets` ranks parameter vectors, not runs, and the `view` field on
    the response says which view it is. The default, `robust`, has one leaderboard entry per
    vector. The entry's own fields are the vector's **worst offset**: the offset where it scored
    worst on the objective, which for `maxdd` is the one with the highest drawdown. `byOffset`
    holds its row at every offset. A vector that holds up at one attach and breaks at another is
    read at the one where it breaks. Entries come in three groups, each ordered by `ranking` over
    the worst-offset rows: vectors finished at every offset, then vectors still missing an
    offset (`complete: false`), then vectors with an aborted run at any offset. A value that is
    not a number counts as the worst. `aborted` and `belowTradeFloor` on an entry are `true`
    when any of its offsets has them. `leaderboardSize` and `truncated` count vectors. Pass
    `offset` to read the sweep at one of its offsets alone (`view: offset`), as a sweep
    submitted with only that `offset` reads. `order=natural` stays flat: one row per run in
    `runIx` order, each row carrying its `offset`.

    `rank` orders the `robust` view by what each vector did **across** its offsets instead of by
    its worst one: the offsets where it gained, and how much, with the metrics and the rules a
    group applies across datasets. The three groups of entries stay. Each entry then carries
    those figures in `acrossOffsets`; its own fields are still the row of its worst offset.

    Args:
        exchange_id (str):  Example: binance.
        type_ (DataSourceType): Managed exchange data sources available for backtesting.

            * `ticker` — trades. Can be prepared, executed and swept.
            * `kline` — aggregated bars (candlesticks). Can be prepared, executed and swept. A run
            reads
              bars of the `cadence` the data was prepared at: you choose the bar width when you
            prepare,
              and the strategy does not fix it. See `PrepareRequest.cadence` for the accepted values.
            * `funding` — funding rates. Can be **prepared but not executed or swept yet**: a
            `funding`
              request to `execute` or `executeSweep` is rejected with `400` before anything is queued,
              and the message names the sources that can be run.
             Example: ticker.
        request_id (str):
        sweep_id (str):
        objective (GetSweepResultObjective | Unset):
        order (GetSweepResultOrder | Unset):  Default: GetSweepResultOrder.RANKED.
        ranking (GetSweepResultRanking | Unset):  Default: GetSweepResultRanking.PLATEAU.
        offset (str | Unset):
        rank (str | Unset):  Example: winRate,totalPnlPct,profitRatio.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExecuteSweepResult | InsufficientScopeError | ResponseError
    """

    return (
        await asyncio_detailed(
            exchange_id=exchange_id,
            type_=type_,
            request_id=request_id,
            sweep_id=sweep_id,
            client=client,
            objective=objective,
            order=order,
            ranking=ranking,
            offset=offset,
            rank=rank,
        )
    ).parsed

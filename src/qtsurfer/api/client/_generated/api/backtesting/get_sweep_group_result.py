from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_source_type import DataSourceType
from ...models.execute_sweep_group_result import ExecuteSweepGroupResult
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    type_: DataSourceType,
    group_id: str,
    *,
    rank: str | Unset = "winRate",
    offset: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["rank"] = rank

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/backtest/user/{type_}/executeSweepGroup/{group_id}".format(
            type_=quote(str(type_), safe=""),
            group_id=quote(str(group_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ExecuteSweepGroupResult | InsufficientScopeError | ResponseError | None:
    if response.status_code == 200:
        response_200 = ExecuteSweepGroupResult.from_dict(response.json())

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
) -> Response[ExecuteSweepGroupResult | InsufficientScopeError | ResponseError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    type_: DataSourceType,
    group_id: str,
    *,
    client: AuthenticatedClient,
    rank: str | Unset = "winRate",
    offset: str | Unset = UNSET,
) -> Response[ExecuteSweepGroupResult | InsufficientScopeError | ResponseError]:
    """Get the progress and the leaderboard of a sweep over several datasets

     Returns the datasets the group froze, how far each one is, and one leaderboard entry per
    parameter vector, scored across the datasets.

    **What an entry says.** For each vector, over the datasets whose sweep has a result for it:

    * `entries` is the number of datasets where the vector closed at least one trade and did not
      abort. A position still open when the data ends, never closed, is not counted, and the row
      of a run does not say it was there.
    * `wins` is the number of entries whose `pnlPct` is above zero. An entry at exactly zero is
      neither a win nor a loss.
    * `winRate` is `wins / entries`. It is absent when the vector has no entries (`entries: 0`).
      It is the share of datasets where the vector gained, not the `winRate` of a run, which is
      the share of its trades that won.
    * `profitRatio` is the sum of the `pnlPct` of the entries above zero over the absolute value
      of the sum of the `pnlPct` of the entries below zero. It is absent when no entry lost,
      because there is nothing to divide by, and then the vector ranks as the best. It is
      absent too when the vector has no entries (`entries: 0`), and such a vector ranks below
      every vector that has one. `entries` tells the two apart.
    * `totalPnlPct` is the sum of `pnlPct` over the entries.
    * `aborted` is `true` when any dataset's run of the vector aborted.

    No field of an entry is ever `null`: one that has no value is left out.

    **With `offsets`** a vector has one run per dataset and offset, and every one of them counts
    as a dataset does above: `entries`, `wins` and the sums are over all of them, `runs` says how
    many there are, and `byDataset` has one item for each, with its `offset`. `offset` in the
    query reads the leaderboard of one offset alone. `datasets` still counts datasets.

    Every sum is of `pnlPct`, never of `pnl`: a collection mixes instruments, `pnl` is in the
    currency of each, and only a percentage of the funds adds up across them. `pnl` is in
    `byDataset` to be read one dataset at a time.

    **Order.** `rank` chooses the order of the leaderboard, and `rank` on each entry is its
    position in it. In every order a vector with at least one entry comes before one with none,
    and a vector aborted on any dataset comes after all the others, whatever its figures;
    within each of those groups the keys of the order apply, and `gridIx` ascending settles a
    tie on all of them. A `profitRatio` that is absent because no entry lost counts as the highest
    value. The keys are the metrics `rank` names, in its order and each descending, and then the
    ones it leaves out, in the order `winRate`, `profitRatio`, `totalPnlPct`. `sweep.objective`
    does not enter: it orders each dataset's own sweep.

    **While it runs.** A vector is counted over the datasets whose sweep has ended, and only
    those: a group that is `RUNNING` is a leaderboard of the datasets finished so far, and it can
    change order as the rest arrive. `datasets` on each entry says how many it counts, and
    `progress` how far the group is. A dataset whose sweep ended `PARTIAL` counts with the runs
    it finished.

    **Status.** `RUNNING` while any dataset's sweep has not ended. `COMPLETED` when all of them
    completed. `PARTIAL` when all have ended and any did not complete, with `failed` naming
    each. `CANCELLED` once the group has been cancelled.

    Each dataset keeps its own `sweepId` and `requestId`, and its own sweep reads with
    `GET /backtest/user/{type}/executeSweep/{requestId}/{sweepId}`, its sensitivity and its
    equity curves included. The grid and the seed are the same in every dataset, so the `gridIx`
    of an entry is the `runIx` of its run in each of them, or its `vectorIx` with `offsets`.

    A group that is unknown, has expired, or is another user's is `404`. A group reported
    finished stops counting as one of your running executions.

    Args:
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
        group_id (str):  Example: grp_5d1e0b7c93a24f68.
        rank (str | Unset):  Default: 'winRate'. Example: winRate,totalPnlPct,profitRatio.
        offset (str | Unset):  Example: 10m.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExecuteSweepGroupResult | InsufficientScopeError | ResponseError]
    """

    kwargs = _get_kwargs(
        type_=type_,
        group_id=group_id,
        rank=rank,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    type_: DataSourceType,
    group_id: str,
    *,
    client: AuthenticatedClient,
    rank: str | Unset = "winRate",
    offset: str | Unset = UNSET,
) -> ExecuteSweepGroupResult | InsufficientScopeError | ResponseError | None:
    """Get the progress and the leaderboard of a sweep over several datasets

     Returns the datasets the group froze, how far each one is, and one leaderboard entry per
    parameter vector, scored across the datasets.

    **What an entry says.** For each vector, over the datasets whose sweep has a result for it:

    * `entries` is the number of datasets where the vector closed at least one trade and did not
      abort. A position still open when the data ends, never closed, is not counted, and the row
      of a run does not say it was there.
    * `wins` is the number of entries whose `pnlPct` is above zero. An entry at exactly zero is
      neither a win nor a loss.
    * `winRate` is `wins / entries`. It is absent when the vector has no entries (`entries: 0`).
      It is the share of datasets where the vector gained, not the `winRate` of a run, which is
      the share of its trades that won.
    * `profitRatio` is the sum of the `pnlPct` of the entries above zero over the absolute value
      of the sum of the `pnlPct` of the entries below zero. It is absent when no entry lost,
      because there is nothing to divide by, and then the vector ranks as the best. It is
      absent too when the vector has no entries (`entries: 0`), and such a vector ranks below
      every vector that has one. `entries` tells the two apart.
    * `totalPnlPct` is the sum of `pnlPct` over the entries.
    * `aborted` is `true` when any dataset's run of the vector aborted.

    No field of an entry is ever `null`: one that has no value is left out.

    **With `offsets`** a vector has one run per dataset and offset, and every one of them counts
    as a dataset does above: `entries`, `wins` and the sums are over all of them, `runs` says how
    many there are, and `byDataset` has one item for each, with its `offset`. `offset` in the
    query reads the leaderboard of one offset alone. `datasets` still counts datasets.

    Every sum is of `pnlPct`, never of `pnl`: a collection mixes instruments, `pnl` is in the
    currency of each, and only a percentage of the funds adds up across them. `pnl` is in
    `byDataset` to be read one dataset at a time.

    **Order.** `rank` chooses the order of the leaderboard, and `rank` on each entry is its
    position in it. In every order a vector with at least one entry comes before one with none,
    and a vector aborted on any dataset comes after all the others, whatever its figures;
    within each of those groups the keys of the order apply, and `gridIx` ascending settles a
    tie on all of them. A `profitRatio` that is absent because no entry lost counts as the highest
    value. The keys are the metrics `rank` names, in its order and each descending, and then the
    ones it leaves out, in the order `winRate`, `profitRatio`, `totalPnlPct`. `sweep.objective`
    does not enter: it orders each dataset's own sweep.

    **While it runs.** A vector is counted over the datasets whose sweep has ended, and only
    those: a group that is `RUNNING` is a leaderboard of the datasets finished so far, and it can
    change order as the rest arrive. `datasets` on each entry says how many it counts, and
    `progress` how far the group is. A dataset whose sweep ended `PARTIAL` counts with the runs
    it finished.

    **Status.** `RUNNING` while any dataset's sweep has not ended. `COMPLETED` when all of them
    completed. `PARTIAL` when all have ended and any did not complete, with `failed` naming
    each. `CANCELLED` once the group has been cancelled.

    Each dataset keeps its own `sweepId` and `requestId`, and its own sweep reads with
    `GET /backtest/user/{type}/executeSweep/{requestId}/{sweepId}`, its sensitivity and its
    equity curves included. The grid and the seed are the same in every dataset, so the `gridIx`
    of an entry is the `runIx` of its run in each of them, or its `vectorIx` with `offsets`.

    A group that is unknown, has expired, or is another user's is `404`. A group reported
    finished stops counting as one of your running executions.

    Args:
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
        group_id (str):  Example: grp_5d1e0b7c93a24f68.
        rank (str | Unset):  Default: 'winRate'. Example: winRate,totalPnlPct,profitRatio.
        offset (str | Unset):  Example: 10m.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExecuteSweepGroupResult | InsufficientScopeError | ResponseError
    """

    return sync_detailed(
        type_=type_,
        group_id=group_id,
        client=client,
        rank=rank,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    type_: DataSourceType,
    group_id: str,
    *,
    client: AuthenticatedClient,
    rank: str | Unset = "winRate",
    offset: str | Unset = UNSET,
) -> Response[ExecuteSweepGroupResult | InsufficientScopeError | ResponseError]:
    """Get the progress and the leaderboard of a sweep over several datasets

     Returns the datasets the group froze, how far each one is, and one leaderboard entry per
    parameter vector, scored across the datasets.

    **What an entry says.** For each vector, over the datasets whose sweep has a result for it:

    * `entries` is the number of datasets where the vector closed at least one trade and did not
      abort. A position still open when the data ends, never closed, is not counted, and the row
      of a run does not say it was there.
    * `wins` is the number of entries whose `pnlPct` is above zero. An entry at exactly zero is
      neither a win nor a loss.
    * `winRate` is `wins / entries`. It is absent when the vector has no entries (`entries: 0`).
      It is the share of datasets where the vector gained, not the `winRate` of a run, which is
      the share of its trades that won.
    * `profitRatio` is the sum of the `pnlPct` of the entries above zero over the absolute value
      of the sum of the `pnlPct` of the entries below zero. It is absent when no entry lost,
      because there is nothing to divide by, and then the vector ranks as the best. It is
      absent too when the vector has no entries (`entries: 0`), and such a vector ranks below
      every vector that has one. `entries` tells the two apart.
    * `totalPnlPct` is the sum of `pnlPct` over the entries.
    * `aborted` is `true` when any dataset's run of the vector aborted.

    No field of an entry is ever `null`: one that has no value is left out.

    **With `offsets`** a vector has one run per dataset and offset, and every one of them counts
    as a dataset does above: `entries`, `wins` and the sums are over all of them, `runs` says how
    many there are, and `byDataset` has one item for each, with its `offset`. `offset` in the
    query reads the leaderboard of one offset alone. `datasets` still counts datasets.

    Every sum is of `pnlPct`, never of `pnl`: a collection mixes instruments, `pnl` is in the
    currency of each, and only a percentage of the funds adds up across them. `pnl` is in
    `byDataset` to be read one dataset at a time.

    **Order.** `rank` chooses the order of the leaderboard, and `rank` on each entry is its
    position in it. In every order a vector with at least one entry comes before one with none,
    and a vector aborted on any dataset comes after all the others, whatever its figures;
    within each of those groups the keys of the order apply, and `gridIx` ascending settles a
    tie on all of them. A `profitRatio` that is absent because no entry lost counts as the highest
    value. The keys are the metrics `rank` names, in its order and each descending, and then the
    ones it leaves out, in the order `winRate`, `profitRatio`, `totalPnlPct`. `sweep.objective`
    does not enter: it orders each dataset's own sweep.

    **While it runs.** A vector is counted over the datasets whose sweep has ended, and only
    those: a group that is `RUNNING` is a leaderboard of the datasets finished so far, and it can
    change order as the rest arrive. `datasets` on each entry says how many it counts, and
    `progress` how far the group is. A dataset whose sweep ended `PARTIAL` counts with the runs
    it finished.

    **Status.** `RUNNING` while any dataset's sweep has not ended. `COMPLETED` when all of them
    completed. `PARTIAL` when all have ended and any did not complete, with `failed` naming
    each. `CANCELLED` once the group has been cancelled.

    Each dataset keeps its own `sweepId` and `requestId`, and its own sweep reads with
    `GET /backtest/user/{type}/executeSweep/{requestId}/{sweepId}`, its sensitivity and its
    equity curves included. The grid and the seed are the same in every dataset, so the `gridIx`
    of an entry is the `runIx` of its run in each of them, or its `vectorIx` with `offsets`.

    A group that is unknown, has expired, or is another user's is `404`. A group reported
    finished stops counting as one of your running executions.

    Args:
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
        group_id (str):  Example: grp_5d1e0b7c93a24f68.
        rank (str | Unset):  Default: 'winRate'. Example: winRate,totalPnlPct,profitRatio.
        offset (str | Unset):  Example: 10m.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExecuteSweepGroupResult | InsufficientScopeError | ResponseError]
    """

    kwargs = _get_kwargs(
        type_=type_,
        group_id=group_id,
        rank=rank,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    type_: DataSourceType,
    group_id: str,
    *,
    client: AuthenticatedClient,
    rank: str | Unset = "winRate",
    offset: str | Unset = UNSET,
) -> ExecuteSweepGroupResult | InsufficientScopeError | ResponseError | None:
    """Get the progress and the leaderboard of a sweep over several datasets

     Returns the datasets the group froze, how far each one is, and one leaderboard entry per
    parameter vector, scored across the datasets.

    **What an entry says.** For each vector, over the datasets whose sweep has a result for it:

    * `entries` is the number of datasets where the vector closed at least one trade and did not
      abort. A position still open when the data ends, never closed, is not counted, and the row
      of a run does not say it was there.
    * `wins` is the number of entries whose `pnlPct` is above zero. An entry at exactly zero is
      neither a win nor a loss.
    * `winRate` is `wins / entries`. It is absent when the vector has no entries (`entries: 0`).
      It is the share of datasets where the vector gained, not the `winRate` of a run, which is
      the share of its trades that won.
    * `profitRatio` is the sum of the `pnlPct` of the entries above zero over the absolute value
      of the sum of the `pnlPct` of the entries below zero. It is absent when no entry lost,
      because there is nothing to divide by, and then the vector ranks as the best. It is
      absent too when the vector has no entries (`entries: 0`), and such a vector ranks below
      every vector that has one. `entries` tells the two apart.
    * `totalPnlPct` is the sum of `pnlPct` over the entries.
    * `aborted` is `true` when any dataset's run of the vector aborted.

    No field of an entry is ever `null`: one that has no value is left out.

    **With `offsets`** a vector has one run per dataset and offset, and every one of them counts
    as a dataset does above: `entries`, `wins` and the sums are over all of them, `runs` says how
    many there are, and `byDataset` has one item for each, with its `offset`. `offset` in the
    query reads the leaderboard of one offset alone. `datasets` still counts datasets.

    Every sum is of `pnlPct`, never of `pnl`: a collection mixes instruments, `pnl` is in the
    currency of each, and only a percentage of the funds adds up across them. `pnl` is in
    `byDataset` to be read one dataset at a time.

    **Order.** `rank` chooses the order of the leaderboard, and `rank` on each entry is its
    position in it. In every order a vector with at least one entry comes before one with none,
    and a vector aborted on any dataset comes after all the others, whatever its figures;
    within each of those groups the keys of the order apply, and `gridIx` ascending settles a
    tie on all of them. A `profitRatio` that is absent because no entry lost counts as the highest
    value. The keys are the metrics `rank` names, in its order and each descending, and then the
    ones it leaves out, in the order `winRate`, `profitRatio`, `totalPnlPct`. `sweep.objective`
    does not enter: it orders each dataset's own sweep.

    **While it runs.** A vector is counted over the datasets whose sweep has ended, and only
    those: a group that is `RUNNING` is a leaderboard of the datasets finished so far, and it can
    change order as the rest arrive. `datasets` on each entry says how many it counts, and
    `progress` how far the group is. A dataset whose sweep ended `PARTIAL` counts with the runs
    it finished.

    **Status.** `RUNNING` while any dataset's sweep has not ended. `COMPLETED` when all of them
    completed. `PARTIAL` when all have ended and any did not complete, with `failed` naming
    each. `CANCELLED` once the group has been cancelled.

    Each dataset keeps its own `sweepId` and `requestId`, and its own sweep reads with
    `GET /backtest/user/{type}/executeSweep/{requestId}/{sweepId}`, its sensitivity and its
    equity curves included. The grid and the seed are the same in every dataset, so the `gridIx`
    of an entry is the `runIx` of its run in each of them, or its `vectorIx` with `offsets`.

    A group that is unknown, has expired, or is another user's is `404`. A group reported
    finished stops counting as one of your running executions.

    Args:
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
        group_id (str):  Example: grp_5d1e0b7c93a24f68.
        rank (str | Unset):  Default: 'winRate'. Example: winRate,totalPnlPct,profitRatio.
        offset (str | Unset):  Example: 10m.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExecuteSweepGroupResult | InsufficientScopeError | ResponseError
    """

    return (
        await asyncio_detailed(
            type_=type_,
            group_id=group_id,
            client=client,
            rank=rank,
            offset=offset,
        )
    ).parsed

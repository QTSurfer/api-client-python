from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_source_type import DataSourceType
from ...models.execute_sweep_accepted import ExecuteSweepAccepted
from ...models.execute_sweep_request import ExecuteSweepRequest
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.plan_required_error import PlanRequiredError
from ...models.response_error import ResponseError
from ...types import Response


def _get_kwargs(
    exchange_id: str,
    type_: DataSourceType,
    request_id: str,
    *,
    body: ExecuteSweepRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/backtest/{exchange_id}/{type_}/executeSweep/{request_id}".format(
            exchange_id=quote(str(exchange_id), safe=""),
            type_=quote(str(type_), safe=""),
            request_id=quote(str(request_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ExecuteSweepAccepted | InsufficientScopeError | PlanRequiredError | ResponseError | None:
    if response.status_code == 202:
        response_202 = ExecuteSweepAccepted.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = ResponseError.from_dict(response.json())

        return response_400

    if response.status_code == 402:
        response_402 = PlanRequiredError.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = InsufficientScopeError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ResponseError.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ResponseError.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = ResponseError.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ExecuteSweepAccepted | InsufficientScopeError | PlanRequiredError | ResponseError]:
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
    *,
    client: AuthenticatedClient,
    body: ExecuteSweepRequest,
) -> Response[ExecuteSweepAccepted | InsufficientScopeError | PlanRequiredError | ResponseError]:
    r"""Execute a parameter sweep over prepared data

     Runs a parameter matrix over the single immutable dataset identified by `requestId`.
    The backend expands and executes the matrix internally; clients poll the returned
    `sweepId` for incremental results.

    `type` must be `ticker` or `kline`; a `kline` sweep, walk-forward included, runs over bars of
    the cadence the request was prepared at. `funding` can be prepared but not swept yet: it is
    rejected with `400` before anything is queued.

    Supplying `walkForward` runs the sweep in a different mode entirely. Instead of scoring
    every parameter vector once over the whole range, the data is split into F sequential
    folds; each fold optimizes the full grid on its own window and then scores only its winner
    on the window immediately after — data that winner was not chosen on. It answers a harder
    question than a leaderboard: not \"which parameters won\", but \"does re-optimizing this
    periodically actually work\". Omit the block and nothing changes, including the response.

    The cost is the reason it is opt-in rather than always on: F folds × (N vectors + 1), the
    grid on each fold's window plus one more run, its winner on the window after it. So a
    4-fold run over a 500-point grid is 4 × 501 = 2004 backtests where the plain sweep is 500.
    The request is rejected when `folds × grid size` exceeds the platform's ceiling on the runs
    of one sweep.

    Supplying `offsets` runs the same grid at several late attaches in one sweep, and ranks each
    parameter vector by how it did at its worst offset. It costs the grid times the number of
    offsets, and cannot be combined with `offset` or with `walkForward`.

    Supplying `attachContext` gives the strategy of every run the same text in `onAttach`, as
    it reads a notice's `data` in a live run. It is one map for the whole sweep: every offset
    and every walk-forward fold reads the same one. A sweep without it is the sweep it always
    was, with the same `sweepId`. See `AttachContext`.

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
        body (ExecuteSweepRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExecuteSweepAccepted | InsufficientScopeError | PlanRequiredError | ResponseError]
    """

    kwargs = _get_kwargs(
        exchange_id=exchange_id,
        type_=type_,
        request_id=request_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    exchange_id: str,
    type_: DataSourceType,
    request_id: str,
    *,
    client: AuthenticatedClient,
    body: ExecuteSweepRequest,
) -> ExecuteSweepAccepted | InsufficientScopeError | PlanRequiredError | ResponseError | None:
    r"""Execute a parameter sweep over prepared data

     Runs a parameter matrix over the single immutable dataset identified by `requestId`.
    The backend expands and executes the matrix internally; clients poll the returned
    `sweepId` for incremental results.

    `type` must be `ticker` or `kline`; a `kline` sweep, walk-forward included, runs over bars of
    the cadence the request was prepared at. `funding` can be prepared but not swept yet: it is
    rejected with `400` before anything is queued.

    Supplying `walkForward` runs the sweep in a different mode entirely. Instead of scoring
    every parameter vector once over the whole range, the data is split into F sequential
    folds; each fold optimizes the full grid on its own window and then scores only its winner
    on the window immediately after — data that winner was not chosen on. It answers a harder
    question than a leaderboard: not \"which parameters won\", but \"does re-optimizing this
    periodically actually work\". Omit the block and nothing changes, including the response.

    The cost is the reason it is opt-in rather than always on: F folds × (N vectors + 1), the
    grid on each fold's window plus one more run, its winner on the window after it. So a
    4-fold run over a 500-point grid is 4 × 501 = 2004 backtests where the plain sweep is 500.
    The request is rejected when `folds × grid size` exceeds the platform's ceiling on the runs
    of one sweep.

    Supplying `offsets` runs the same grid at several late attaches in one sweep, and ranks each
    parameter vector by how it did at its worst offset. It costs the grid times the number of
    offsets, and cannot be combined with `offset` or with `walkForward`.

    Supplying `attachContext` gives the strategy of every run the same text in `onAttach`, as
    it reads a notice's `data` in a live run. It is one map for the whole sweep: every offset
    and every walk-forward fold reads the same one. A sweep without it is the sweep it always
    was, with the same `sweepId`. See `AttachContext`.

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
        body (ExecuteSweepRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExecuteSweepAccepted | InsufficientScopeError | PlanRequiredError | ResponseError
    """

    return sync_detailed(
        exchange_id=exchange_id,
        type_=type_,
        request_id=request_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    exchange_id: str,
    type_: DataSourceType,
    request_id: str,
    *,
    client: AuthenticatedClient,
    body: ExecuteSweepRequest,
) -> Response[ExecuteSweepAccepted | InsufficientScopeError | PlanRequiredError | ResponseError]:
    r"""Execute a parameter sweep over prepared data

     Runs a parameter matrix over the single immutable dataset identified by `requestId`.
    The backend expands and executes the matrix internally; clients poll the returned
    `sweepId` for incremental results.

    `type` must be `ticker` or `kline`; a `kline` sweep, walk-forward included, runs over bars of
    the cadence the request was prepared at. `funding` can be prepared but not swept yet: it is
    rejected with `400` before anything is queued.

    Supplying `walkForward` runs the sweep in a different mode entirely. Instead of scoring
    every parameter vector once over the whole range, the data is split into F sequential
    folds; each fold optimizes the full grid on its own window and then scores only its winner
    on the window immediately after — data that winner was not chosen on. It answers a harder
    question than a leaderboard: not \"which parameters won\", but \"does re-optimizing this
    periodically actually work\". Omit the block and nothing changes, including the response.

    The cost is the reason it is opt-in rather than always on: F folds × (N vectors + 1), the
    grid on each fold's window plus one more run, its winner on the window after it. So a
    4-fold run over a 500-point grid is 4 × 501 = 2004 backtests where the plain sweep is 500.
    The request is rejected when `folds × grid size` exceeds the platform's ceiling on the runs
    of one sweep.

    Supplying `offsets` runs the same grid at several late attaches in one sweep, and ranks each
    parameter vector by how it did at its worst offset. It costs the grid times the number of
    offsets, and cannot be combined with `offset` or with `walkForward`.

    Supplying `attachContext` gives the strategy of every run the same text in `onAttach`, as
    it reads a notice's `data` in a live run. It is one map for the whole sweep: every offset
    and every walk-forward fold reads the same one. A sweep without it is the sweep it always
    was, with the same `sweepId`. See `AttachContext`.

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
        body (ExecuteSweepRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExecuteSweepAccepted | InsufficientScopeError | PlanRequiredError | ResponseError]
    """

    kwargs = _get_kwargs(
        exchange_id=exchange_id,
        type_=type_,
        request_id=request_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    exchange_id: str,
    type_: DataSourceType,
    request_id: str,
    *,
    client: AuthenticatedClient,
    body: ExecuteSweepRequest,
) -> ExecuteSweepAccepted | InsufficientScopeError | PlanRequiredError | ResponseError | None:
    r"""Execute a parameter sweep over prepared data

     Runs a parameter matrix over the single immutable dataset identified by `requestId`.
    The backend expands and executes the matrix internally; clients poll the returned
    `sweepId` for incremental results.

    `type` must be `ticker` or `kline`; a `kline` sweep, walk-forward included, runs over bars of
    the cadence the request was prepared at. `funding` can be prepared but not swept yet: it is
    rejected with `400` before anything is queued.

    Supplying `walkForward` runs the sweep in a different mode entirely. Instead of scoring
    every parameter vector once over the whole range, the data is split into F sequential
    folds; each fold optimizes the full grid on its own window and then scores only its winner
    on the window immediately after — data that winner was not chosen on. It answers a harder
    question than a leaderboard: not \"which parameters won\", but \"does re-optimizing this
    periodically actually work\". Omit the block and nothing changes, including the response.

    The cost is the reason it is opt-in rather than always on: F folds × (N vectors + 1), the
    grid on each fold's window plus one more run, its winner on the window after it. So a
    4-fold run over a 500-point grid is 4 × 501 = 2004 backtests where the plain sweep is 500.
    The request is rejected when `folds × grid size` exceeds the platform's ceiling on the runs
    of one sweep.

    Supplying `offsets` runs the same grid at several late attaches in one sweep, and ranks each
    parameter vector by how it did at its worst offset. It costs the grid times the number of
    offsets, and cannot be combined with `offset` or with `walkForward`.

    Supplying `attachContext` gives the strategy of every run the same text in `onAttach`, as
    it reads a notice's `data` in a live run. It is one map for the whole sweep: every offset
    and every walk-forward fold reads the same one. A sweep without it is the sweep it always
    was, with the same `sweepId`. See `AttachContext`.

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
        body (ExecuteSweepRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExecuteSweepAccepted | InsufficientScopeError | PlanRequiredError | ResponseError
    """

    return (
        await asyncio_detailed(
            exchange_id=exchange_id,
            type_=type_,
            request_id=request_id,
            client=client,
            body=body,
        )
    ).parsed

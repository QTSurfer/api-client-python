from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_source_type import DataSourceType
from ...models.execute_sweep_request import ExecuteSweepRequest
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.plan_required_error import PlanRequiredError
from ...models.response_error import ResponseError
from ...models.sweep_validation import SweepValidation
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
        "url": "/backtest/{exchange_id}/{type_}/executeSweep/{request_id}/validate".format(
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
) -> InsufficientScopeError | PlanRequiredError | ResponseError | SweepValidation | None:
    if response.status_code == 200:
        response_200 = SweepValidation.from_dict(response.json())

        return response_200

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[InsufficientScopeError | PlanRequiredError | ResponseError | SweepValidation]:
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
) -> Response[InsufficientScopeError | PlanRequiredError | ResponseError | SweepValidation]:
    """Check a parameter sweep without running it

     Takes the body `POST /backtest/{exchangeId}/{type}/executeSweep/{requestId}` takes, checks it
    the same way and says what the sweep would be, without starting anything: nothing is queued
    and nothing counts against your plan. A body the sweep would refuse is refused here with the
    same status and message.

    Unlike the sweep, which stops at the first offset outside the data the prepare covers, the
    answer lists every such offset with the reason, so all of them can be moved in one go; the
    rest of the answer describes the sweep as if they were inside. A `200` does not promise the
    sweep will be accepted: capacity and the runs you already have running are counted only
    when it is submitted.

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
        Response[InsufficientScopeError | PlanRequiredError | ResponseError | SweepValidation]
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
) -> InsufficientScopeError | PlanRequiredError | ResponseError | SweepValidation | None:
    """Check a parameter sweep without running it

     Takes the body `POST /backtest/{exchangeId}/{type}/executeSweep/{requestId}` takes, checks it
    the same way and says what the sweep would be, without starting anything: nothing is queued
    and nothing counts against your plan. A body the sweep would refuse is refused here with the
    same status and message.

    Unlike the sweep, which stops at the first offset outside the data the prepare covers, the
    answer lists every such offset with the reason, so all of them can be moved in one go; the
    rest of the answer describes the sweep as if they were inside. A `200` does not promise the
    sweep will be accepted: capacity and the runs you already have running are counted only
    when it is submitted.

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
        InsufficientScopeError | PlanRequiredError | ResponseError | SweepValidation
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
) -> Response[InsufficientScopeError | PlanRequiredError | ResponseError | SweepValidation]:
    """Check a parameter sweep without running it

     Takes the body `POST /backtest/{exchangeId}/{type}/executeSweep/{requestId}` takes, checks it
    the same way and says what the sweep would be, without starting anything: nothing is queued
    and nothing counts against your plan. A body the sweep would refuse is refused here with the
    same status and message.

    Unlike the sweep, which stops at the first offset outside the data the prepare covers, the
    answer lists every such offset with the reason, so all of them can be moved in one go; the
    rest of the answer describes the sweep as if they were inside. A `200` does not promise the
    sweep will be accepted: capacity and the runs you already have running are counted only
    when it is submitted.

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
        Response[InsufficientScopeError | PlanRequiredError | ResponseError | SweepValidation]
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
) -> InsufficientScopeError | PlanRequiredError | ResponseError | SweepValidation | None:
    """Check a parameter sweep without running it

     Takes the body `POST /backtest/{exchangeId}/{type}/executeSweep/{requestId}` takes, checks it
    the same way and says what the sweep would be, without starting anything: nothing is queued
    and nothing counts against your plan. A body the sweep would refuse is refused here with the
    same status and message.

    Unlike the sweep, which stops at the first offset outside the data the prepare covers, the
    answer lists every such offset with the reason, so all of them can be moved in one go; the
    rest of the answer describes the sweep as if they were inside. A `200` does not promise the
    sweep will be accepted: capacity and the runs you already have running are counted only
    when it is submitted.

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
        InsufficientScopeError | PlanRequiredError | ResponseError | SweepValidation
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

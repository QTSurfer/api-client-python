from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cancel_sweep_group_response_200 import CancelSweepGroupResponse200
from ...models.data_source_type import DataSourceType
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.response_error import ResponseError
from ...types import Response


def _get_kwargs(
    type_: DataSourceType,
    group_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/backtest/user/{type_}/executeSweepGroup/{group_id}".format(
            type_=quote(str(type_), safe=""),
            group_id=quote(str(group_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CancelSweepGroupResponse200 | InsufficientScopeError | ResponseError | None:
    if response.status_code == 200:
        response_200 = CancelSweepGroupResponse200.from_dict(response.json())

        return response_200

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
) -> Response[CancelSweepGroupResponse200 | InsufficientScopeError | ResponseError]:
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
) -> Response[CancelSweepGroupResponse200 | InsufficientScopeError | ResponseError]:
    """Cancel a sweep over several datasets

     Requests the cancellation of the group and of the sweep of every dataset in it. The group
    reports `status: CANCELLED` as soon as the request is accepted, and it stops counting as one
    of your running executions.

    As for a single sweep, cancelling is a request, not a stop: runs already in flight keep
    going until they finish. The datasets whose sweep had already finished stay in the
    leaderboard; the ones that were cut short add nothing to it.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CancelSweepGroupResponse200 | InsufficientScopeError | ResponseError]
    """

    kwargs = _get_kwargs(
        type_=type_,
        group_id=group_id,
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
) -> CancelSweepGroupResponse200 | InsufficientScopeError | ResponseError | None:
    """Cancel a sweep over several datasets

     Requests the cancellation of the group and of the sweep of every dataset in it. The group
    reports `status: CANCELLED` as soon as the request is accepted, and it stops counting as one
    of your running executions.

    As for a single sweep, cancelling is a request, not a stop: runs already in flight keep
    going until they finish. The datasets whose sweep had already finished stay in the
    leaderboard; the ones that were cut short add nothing to it.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CancelSweepGroupResponse200 | InsufficientScopeError | ResponseError
    """

    return sync_detailed(
        type_=type_,
        group_id=group_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    type_: DataSourceType,
    group_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[CancelSweepGroupResponse200 | InsufficientScopeError | ResponseError]:
    """Cancel a sweep over several datasets

     Requests the cancellation of the group and of the sweep of every dataset in it. The group
    reports `status: CANCELLED` as soon as the request is accepted, and it stops counting as one
    of your running executions.

    As for a single sweep, cancelling is a request, not a stop: runs already in flight keep
    going until they finish. The datasets whose sweep had already finished stay in the
    leaderboard; the ones that were cut short add nothing to it.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CancelSweepGroupResponse200 | InsufficientScopeError | ResponseError]
    """

    kwargs = _get_kwargs(
        type_=type_,
        group_id=group_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    type_: DataSourceType,
    group_id: str,
    *,
    client: AuthenticatedClient,
) -> CancelSweepGroupResponse200 | InsufficientScopeError | ResponseError | None:
    """Cancel a sweep over several datasets

     Requests the cancellation of the group and of the sweep of every dataset in it. The group
    reports `status: CANCELLED` as soon as the request is accepted, and it stops counting as one
    of your running executions.

    As for a single sweep, cancelling is a request, not a stop: runs already in flight keep
    going until they finish. The datasets whose sweep had already finished stay in the
    leaderboard; the ones that were cut short add nothing to it.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CancelSweepGroupResponse200 | InsufficientScopeError | ResponseError
    """

    return (
        await asyncio_detailed(
            type_=type_,
            group_id=group_id,
            client=client,
        )
    ).parsed

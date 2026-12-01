from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.live_trade_page import LiveTradePage
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    run_id: str,
    *,
    instrument: str | Unset = UNSET,
    instrument_id: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["instrument"] = instrument

    params["instrumentId"] = instrument_id

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/{run_id}/trades".format(
            run_id=quote(str(run_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> InsufficientScopeError | LiveTradePage | ResponseError | None:
    if response.status_code == 200:
        response_200 = LiveTradePage.from_dict(response.json())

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
) -> Response[InsufficientScopeError | LiveTradePage | ResponseError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient,
    instrument: str | Unset = UNSET,
    instrument_id: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> Response[InsufficientScopeError | LiveTradePage | ResponseError]:
    """List the trades a paper run closed

     The trades the run's paper trading closed, newest first, kept with the run: unlike its signals, they
    are not
    discarded as time goes by. Each says its account, its instrument (`symbol`, and `id` for a pool, its
    address,
    when the run's sources name it), when it was opened and closed and for how long it was held, what
    went in
    and came out, the PnL and the gain as a percent of what went in. The positions still open are in
    `GET /live/{runId}/paper`. Read by whoever may read the run's paper trading.

    Args:
        run_id (str):
        instrument (str | Unset):
        instrument_id (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InsufficientScopeError | LiveTradePage | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        instrument=instrument,
        instrument_id=instrument_id,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    run_id: str,
    *,
    client: AuthenticatedClient,
    instrument: str | Unset = UNSET,
    instrument_id: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> InsufficientScopeError | LiveTradePage | ResponseError | None:
    """List the trades a paper run closed

     The trades the run's paper trading closed, newest first, kept with the run: unlike its signals, they
    are not
    discarded as time goes by. Each says its account, its instrument (`symbol`, and `id` for a pool, its
    address,
    when the run's sources name it), when it was opened and closed and for how long it was held, what
    went in
    and came out, the PnL and the gain as a percent of what went in. The positions still open are in
    `GET /live/{runId}/paper`. Read by whoever may read the run's paper trading.

    Args:
        run_id (str):
        instrument (str | Unset):
        instrument_id (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InsufficientScopeError | LiveTradePage | ResponseError
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
        instrument=instrument,
        instrument_id=instrument_id,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient,
    instrument: str | Unset = UNSET,
    instrument_id: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> Response[InsufficientScopeError | LiveTradePage | ResponseError]:
    """List the trades a paper run closed

     The trades the run's paper trading closed, newest first, kept with the run: unlike its signals, they
    are not
    discarded as time goes by. Each says its account, its instrument (`symbol`, and `id` for a pool, its
    address,
    when the run's sources name it), when it was opened and closed and for how long it was held, what
    went in
    and came out, the PnL and the gain as a percent of what went in. The positions still open are in
    `GET /live/{runId}/paper`. Read by whoever may read the run's paper trading.

    Args:
        run_id (str):
        instrument (str | Unset):
        instrument_id (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InsufficientScopeError | LiveTradePage | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        instrument=instrument,
        instrument_id=instrument_id,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    *,
    client: AuthenticatedClient,
    instrument: str | Unset = UNSET,
    instrument_id: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> InsufficientScopeError | LiveTradePage | ResponseError | None:
    """List the trades a paper run closed

     The trades the run's paper trading closed, newest first, kept with the run: unlike its signals, they
    are not
    discarded as time goes by. Each says its account, its instrument (`symbol`, and `id` for a pool, its
    address,
    when the run's sources name it), when it was opened and closed and for how long it was held, what
    went in
    and came out, the PnL and the gain as a percent of what went in. The positions still open are in
    `GET /live/{runId}/paper`. Read by whoever may read the run's paper trading.

    Args:
        run_id (str):
        instrument (str | Unset):
        instrument_id (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InsufficientScopeError | LiveTradePage | ResponseError
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
            instrument=instrument,
            instrument_id=instrument_id,
            cursor=cursor,
            limit=limit,
        )
    ).parsed

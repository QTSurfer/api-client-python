from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.live_paper_account_list import LivePaperAccountList
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_none_match, Unset):
        headers["If-None-Match"] = if_none_match

    params: dict[str, Any] = {}

    params["runId"] = run_id

    params["strategyId"] = strategy_id

    params["state"] = state

    params["sinceMs"] = since_ms

    params["currency"] = currency

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/paper/accounts",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InsufficientScopeError | LivePaperAccountList | ResponseError | None:
    if response.status_code == 200:
        response_200 = LivePaperAccountList.from_dict(response.json())

        return response_200

    if response.status_code == 304:
        response_304 = cast(Any, None)
        return response_304

    if response.status_code == 400:
        response_400 = ResponseError.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = InsufficientScopeError.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | InsufficientScopeError | LivePaperAccountList | ResponseError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperAccountList | ResponseError]:
    """Read the accounts of your paper runs

     Every paper account of your runs, one entry per account, with the filters of
    `GET /live/paper/summary`. An entry is what an account of `GET /live/{runId}/paper` says
    (funding, equity, realised and unrealised PnL, trades, gaps and its KPIs) and the run it
    belongs to. Its open positions and its breakdown per instrument stay in the run's own read.

    Runs come newest first and each run's accounts in their order. Paged with `limit` and
    `_links.next`; the cursor is a position, so a run started while you page does not move the
    next page. A cursor whose run no longer matches the filters (its state changed under
    `state`) is a `400`: start again without it. The answer carries an `ETag`; sent back in
    `If-None-Match` it gets `304` while nothing changed.

    Args:
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperAccountList | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        strategy_id=strategy_id,
        state=state,
        since_ms=since_ms,
        currency=currency,
        limit=limit,
        cursor=cursor,
        if_none_match=if_none_match,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperAccountList | ResponseError | None:
    """Read the accounts of your paper runs

     Every paper account of your runs, one entry per account, with the filters of
    `GET /live/paper/summary`. An entry is what an account of `GET /live/{runId}/paper` says
    (funding, equity, realised and unrealised PnL, trades, gaps and its KPIs) and the run it
    belongs to. Its open positions and its breakdown per instrument stay in the run's own read.

    Runs come newest first and each run's accounts in their order. Paged with `limit` and
    `_links.next`; the cursor is a position, so a run started while you page does not move the
    next page. A cursor whose run no longer matches the filters (its state changed under
    `state`) is a `400`: start again without it. The answer carries an `ETag`; sent back in
    `If-None-Match` it gets `304` while nothing changed.

    Args:
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperAccountList | ResponseError
    """

    return sync_detailed(
        client=client,
        run_id=run_id,
        strategy_id=strategy_id,
        state=state,
        since_ms=since_ms,
        currency=currency,
        limit=limit,
        cursor=cursor,
        if_none_match=if_none_match,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperAccountList | ResponseError]:
    """Read the accounts of your paper runs

     Every paper account of your runs, one entry per account, with the filters of
    `GET /live/paper/summary`. An entry is what an account of `GET /live/{runId}/paper` says
    (funding, equity, realised and unrealised PnL, trades, gaps and its KPIs) and the run it
    belongs to. Its open positions and its breakdown per instrument stay in the run's own read.

    Runs come newest first and each run's accounts in their order. Paged with `limit` and
    `_links.next`; the cursor is a position, so a run started while you page does not move the
    next page. A cursor whose run no longer matches the filters (its state changed under
    `state`) is a `400`: start again without it. The answer carries an `ETag`; sent back in
    `If-None-Match` it gets `304` while nothing changed.

    Args:
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperAccountList | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        strategy_id=strategy_id,
        state=state,
        since_ms=since_ms,
        currency=currency,
        limit=limit,
        cursor=cursor,
        if_none_match=if_none_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperAccountList | ResponseError | None:
    """Read the accounts of your paper runs

     Every paper account of your runs, one entry per account, with the filters of
    `GET /live/paper/summary`. An entry is what an account of `GET /live/{runId}/paper` says
    (funding, equity, realised and unrealised PnL, trades, gaps and its KPIs) and the run it
    belongs to. Its open positions and its breakdown per instrument stay in the run's own read.

    Runs come newest first and each run's accounts in their order. Paged with `limit` and
    `_links.next`; the cursor is a position, so a run started while you page does not move the
    next page. A cursor whose run no longer matches the filters (its state changed under
    `state`) is a `400`: start again without it. The answer carries an `ETag`; sent back in
    `If-None-Match` it gets `304` while nothing changed.

    Args:
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperAccountList | ResponseError
    """

    return (
        await asyncio_detailed(
            client=client,
            run_id=run_id,
            strategy_id=strategy_id,
            state=state,
            since_ms=since_ms,
            currency=currency,
            limit=limit,
            cursor=cursor,
            if_none_match=if_none_match,
        )
    ).parsed

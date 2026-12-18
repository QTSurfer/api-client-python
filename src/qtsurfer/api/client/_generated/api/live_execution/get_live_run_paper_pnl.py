from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_live_run_paper_pnl_interval import GetLiveRunPaperPnlInterval
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.live_paper_pnl import LivePaperPnl
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    run_id: str,
    *,
    interval: GetLiveRunPaperPnlInterval | Unset = GetLiveRunPaperPnlInterval.VALUE_0,
    since_ms: int | Unset = UNSET,
    until_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    instrument: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_none_match, Unset):
        headers["If-None-Match"] = if_none_match

    params: dict[str, Any] = {}

    json_interval: str | Unset = UNSET
    if not isinstance(interval, Unset):
        json_interval = interval.value

    params["interval"] = json_interval

    params["sinceMs"] = since_ms

    params["untilMs"] = until_ms

    params["currency"] = currency

    params["instrument"] = instrument

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/{run_id}/paper/pnl".format(
            run_id=quote(str(run_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InsufficientScopeError | LivePaperPnl | ResponseError | None:
    if response.status_code == 200:
        response_200 = LivePaperPnl.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = ResponseError.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | InsufficientScopeError | LivePaperPnl | ResponseError]:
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
    interval: GetLiveRunPaperPnlInterval | Unset = GetLiveRunPaperPnlInterval.VALUE_0,
    since_ms: int | Unset = UNSET,
    until_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    instrument: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperPnl | ResponseError]:
    """Read a paper run's PnL per interval

     What was realised in each interval (`realisedPnl`, `closedTrades`, `wins`, `losses`: the
    trades closed in it, so the intervals add up to the realised PnL) and the total PnL at its
    end (`totalPnlAtEnd`, open positions as they were marked then). Intervals are an hour or a
    day, aligned to UTC, from `sinceMs` to `untilMs` (by default just after the run's latest
    point); without `sinceMs` the read starts at a recent interval, never before the run's first
    point. A read of more intervals than one request holds is a `400`.

    `currency` chooses the account and `instrument` one instrument of a shared account. In a run
    with one account per instrument, `instrument` chooses that account and `currency` alone adds
    up the accounts of that currency; several currencies are never added.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        interval (GetLiveRunPaperPnlInterval | Unset):  Default:
            GetLiveRunPaperPnlInterval.VALUE_0.
        since_ms (int | Unset):
        until_ms (int | Unset):
        currency (str | Unset):
        instrument (str | Unset):  Example: BTC/USDT.
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperPnl | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        interval=interval,
        since_ms=since_ms,
        until_ms=until_ms,
        currency=currency,
        instrument=instrument,
        if_none_match=if_none_match,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    run_id: str,
    *,
    client: AuthenticatedClient,
    interval: GetLiveRunPaperPnlInterval | Unset = GetLiveRunPaperPnlInterval.VALUE_0,
    since_ms: int | Unset = UNSET,
    until_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    instrument: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperPnl | ResponseError | None:
    """Read a paper run's PnL per interval

     What was realised in each interval (`realisedPnl`, `closedTrades`, `wins`, `losses`: the
    trades closed in it, so the intervals add up to the realised PnL) and the total PnL at its
    end (`totalPnlAtEnd`, open positions as they were marked then). Intervals are an hour or a
    day, aligned to UTC, from `sinceMs` to `untilMs` (by default just after the run's latest
    point); without `sinceMs` the read starts at a recent interval, never before the run's first
    point. A read of more intervals than one request holds is a `400`.

    `currency` chooses the account and `instrument` one instrument of a shared account. In a run
    with one account per instrument, `instrument` chooses that account and `currency` alone adds
    up the accounts of that currency; several currencies are never added.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        interval (GetLiveRunPaperPnlInterval | Unset):  Default:
            GetLiveRunPaperPnlInterval.VALUE_0.
        since_ms (int | Unset):
        until_ms (int | Unset):
        currency (str | Unset):
        instrument (str | Unset):  Example: BTC/USDT.
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperPnl | ResponseError
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
        interval=interval,
        since_ms=since_ms,
        until_ms=until_ms,
        currency=currency,
        instrument=instrument,
        if_none_match=if_none_match,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient,
    interval: GetLiveRunPaperPnlInterval | Unset = GetLiveRunPaperPnlInterval.VALUE_0,
    since_ms: int | Unset = UNSET,
    until_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    instrument: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperPnl | ResponseError]:
    """Read a paper run's PnL per interval

     What was realised in each interval (`realisedPnl`, `closedTrades`, `wins`, `losses`: the
    trades closed in it, so the intervals add up to the realised PnL) and the total PnL at its
    end (`totalPnlAtEnd`, open positions as they were marked then). Intervals are an hour or a
    day, aligned to UTC, from `sinceMs` to `untilMs` (by default just after the run's latest
    point); without `sinceMs` the read starts at a recent interval, never before the run's first
    point. A read of more intervals than one request holds is a `400`.

    `currency` chooses the account and `instrument` one instrument of a shared account. In a run
    with one account per instrument, `instrument` chooses that account and `currency` alone adds
    up the accounts of that currency; several currencies are never added.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        interval (GetLiveRunPaperPnlInterval | Unset):  Default:
            GetLiveRunPaperPnlInterval.VALUE_0.
        since_ms (int | Unset):
        until_ms (int | Unset):
        currency (str | Unset):
        instrument (str | Unset):  Example: BTC/USDT.
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperPnl | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        interval=interval,
        since_ms=since_ms,
        until_ms=until_ms,
        currency=currency,
        instrument=instrument,
        if_none_match=if_none_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    *,
    client: AuthenticatedClient,
    interval: GetLiveRunPaperPnlInterval | Unset = GetLiveRunPaperPnlInterval.VALUE_0,
    since_ms: int | Unset = UNSET,
    until_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    instrument: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperPnl | ResponseError | None:
    """Read a paper run's PnL per interval

     What was realised in each interval (`realisedPnl`, `closedTrades`, `wins`, `losses`: the
    trades closed in it, so the intervals add up to the realised PnL) and the total PnL at its
    end (`totalPnlAtEnd`, open positions as they were marked then). Intervals are an hour or a
    day, aligned to UTC, from `sinceMs` to `untilMs` (by default just after the run's latest
    point); without `sinceMs` the read starts at a recent interval, never before the run's first
    point. A read of more intervals than one request holds is a `400`.

    `currency` chooses the account and `instrument` one instrument of a shared account. In a run
    with one account per instrument, `instrument` chooses that account and `currency` alone adds
    up the accounts of that currency; several currencies are never added.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        interval (GetLiveRunPaperPnlInterval | Unset):  Default:
            GetLiveRunPaperPnlInterval.VALUE_0.
        since_ms (int | Unset):
        until_ms (int | Unset):
        currency (str | Unset):
        instrument (str | Unset):  Example: BTC/USDT.
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperPnl | ResponseError
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
            interval=interval,
            since_ms=since_ms,
            until_ms=until_ms,
            currency=currency,
            instrument=instrument,
            if_none_match=if_none_match,
        )
    ).parsed

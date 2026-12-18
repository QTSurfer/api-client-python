from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_live_run_paper_instruments_order import GetLiveRunPaperInstrumentsOrder
from ...models.get_live_run_paper_instruments_sort import GetLiveRunPaperInstrumentsSort
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.live_paper_instrument_list import LivePaperInstrumentList
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    run_id: str,
    *,
    sort: GetLiveRunPaperInstrumentsSort | Unset = GetLiveRunPaperInstrumentsSort.TOTALPNL,
    order: GetLiveRunPaperInstrumentsOrder | Unset = GetLiveRunPaperInstrumentsOrder.DESC,
    currency: str | Unset = UNSET,
    instrument: str | Unset = UNSET,
    open_: bool | Unset = UNSET,
    min_trades: int | Unset = UNSET,
    windows: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_none_match, Unset):
        headers["If-None-Match"] = if_none_match

    params: dict[str, Any] = {}

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort.value

    params["sort"] = json_sort

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order.value

    params["order"] = json_order

    params["currency"] = currency

    params["instrument"] = instrument

    params["open"] = open_

    params["minTrades"] = min_trades

    params["windows"] = windows

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/{run_id}/paper/instruments".format(
            run_id=quote(str(run_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InsufficientScopeError | LivePaperInstrumentList | ResponseError | None:
    if response.status_code == 200:
        response_200 = LivePaperInstrumentList.from_dict(response.json())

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
) -> Response[Any | InsufficientScopeError | LivePaperInstrumentList | ResponseError]:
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
    sort: GetLiveRunPaperInstrumentsSort | Unset = GetLiveRunPaperInstrumentsSort.TOTALPNL,
    order: GetLiveRunPaperInstrumentsOrder | Unset = GetLiveRunPaperInstrumentsOrder.DESC,
    currency: str | Unset = UNSET,
    instrument: str | Unset = UNSET,
    open_: bool | Unset = UNSET,
    min_trades: int | Unset = UNSET,
    windows: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperInstrumentList | ResponseError]:
    """List a paper run's instruments

     Every instrument of the run, one item each, the same shape for a shared account and for one
    account per instrument (`account` says which), sorted, filtered and paged by the server.
    `returnPct` is the realised PnL as a percent of `returnBasis`: the shared account's
    funding (`account`) or the instrument's own account's (`own`). Items without the figure
    sorted on come last.

    `windows` gives each item its PnL over each window (`pnl`); for an instrument of a shared
    account its `totalPnl` adds the change of its open position's value over the window, as
    marked at its start.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        sort (GetLiveRunPaperInstrumentsSort | Unset):  Default:
            GetLiveRunPaperInstrumentsSort.TOTALPNL.
        order (GetLiveRunPaperInstrumentsOrder | Unset):  Default:
            GetLiveRunPaperInstrumentsOrder.DESC.
        currency (str | Unset):
        instrument (str | Unset):  Example: BTC/USDT,ETH/USDT.
        open_ (bool | Unset):
        min_trades (int | Unset):
        windows (str | Unset):  Example: 1h,24h.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperInstrumentList | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        sort=sort,
        order=order,
        currency=currency,
        instrument=instrument,
        open_=open_,
        min_trades=min_trades,
        windows=windows,
        limit=limit,
        cursor=cursor,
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
    sort: GetLiveRunPaperInstrumentsSort | Unset = GetLiveRunPaperInstrumentsSort.TOTALPNL,
    order: GetLiveRunPaperInstrumentsOrder | Unset = GetLiveRunPaperInstrumentsOrder.DESC,
    currency: str | Unset = UNSET,
    instrument: str | Unset = UNSET,
    open_: bool | Unset = UNSET,
    min_trades: int | Unset = UNSET,
    windows: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperInstrumentList | ResponseError | None:
    """List a paper run's instruments

     Every instrument of the run, one item each, the same shape for a shared account and for one
    account per instrument (`account` says which), sorted, filtered and paged by the server.
    `returnPct` is the realised PnL as a percent of `returnBasis`: the shared account's
    funding (`account`) or the instrument's own account's (`own`). Items without the figure
    sorted on come last.

    `windows` gives each item its PnL over each window (`pnl`); for an instrument of a shared
    account its `totalPnl` adds the change of its open position's value over the window, as
    marked at its start.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        sort (GetLiveRunPaperInstrumentsSort | Unset):  Default:
            GetLiveRunPaperInstrumentsSort.TOTALPNL.
        order (GetLiveRunPaperInstrumentsOrder | Unset):  Default:
            GetLiveRunPaperInstrumentsOrder.DESC.
        currency (str | Unset):
        instrument (str | Unset):  Example: BTC/USDT,ETH/USDT.
        open_ (bool | Unset):
        min_trades (int | Unset):
        windows (str | Unset):  Example: 1h,24h.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperInstrumentList | ResponseError
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
        sort=sort,
        order=order,
        currency=currency,
        instrument=instrument,
        open_=open_,
        min_trades=min_trades,
        windows=windows,
        limit=limit,
        cursor=cursor,
        if_none_match=if_none_match,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient,
    sort: GetLiveRunPaperInstrumentsSort | Unset = GetLiveRunPaperInstrumentsSort.TOTALPNL,
    order: GetLiveRunPaperInstrumentsOrder | Unset = GetLiveRunPaperInstrumentsOrder.DESC,
    currency: str | Unset = UNSET,
    instrument: str | Unset = UNSET,
    open_: bool | Unset = UNSET,
    min_trades: int | Unset = UNSET,
    windows: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperInstrumentList | ResponseError]:
    """List a paper run's instruments

     Every instrument of the run, one item each, the same shape for a shared account and for one
    account per instrument (`account` says which), sorted, filtered and paged by the server.
    `returnPct` is the realised PnL as a percent of `returnBasis`: the shared account's
    funding (`account`) or the instrument's own account's (`own`). Items without the figure
    sorted on come last.

    `windows` gives each item its PnL over each window (`pnl`); for an instrument of a shared
    account its `totalPnl` adds the change of its open position's value over the window, as
    marked at its start.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        sort (GetLiveRunPaperInstrumentsSort | Unset):  Default:
            GetLiveRunPaperInstrumentsSort.TOTALPNL.
        order (GetLiveRunPaperInstrumentsOrder | Unset):  Default:
            GetLiveRunPaperInstrumentsOrder.DESC.
        currency (str | Unset):
        instrument (str | Unset):  Example: BTC/USDT,ETH/USDT.
        open_ (bool | Unset):
        min_trades (int | Unset):
        windows (str | Unset):  Example: 1h,24h.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperInstrumentList | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        sort=sort,
        order=order,
        currency=currency,
        instrument=instrument,
        open_=open_,
        min_trades=min_trades,
        windows=windows,
        limit=limit,
        cursor=cursor,
        if_none_match=if_none_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    *,
    client: AuthenticatedClient,
    sort: GetLiveRunPaperInstrumentsSort | Unset = GetLiveRunPaperInstrumentsSort.TOTALPNL,
    order: GetLiveRunPaperInstrumentsOrder | Unset = GetLiveRunPaperInstrumentsOrder.DESC,
    currency: str | Unset = UNSET,
    instrument: str | Unset = UNSET,
    open_: bool | Unset = UNSET,
    min_trades: int | Unset = UNSET,
    windows: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperInstrumentList | ResponseError | None:
    """List a paper run's instruments

     Every instrument of the run, one item each, the same shape for a shared account and for one
    account per instrument (`account` says which), sorted, filtered and paged by the server.
    `returnPct` is the realised PnL as a percent of `returnBasis`: the shared account's
    funding (`account`) or the instrument's own account's (`own`). Items without the figure
    sorted on come last.

    `windows` gives each item its PnL over each window (`pnl`); for an instrument of a shared
    account its `totalPnl` adds the change of its open position's value over the window, as
    marked at its start.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        sort (GetLiveRunPaperInstrumentsSort | Unset):  Default:
            GetLiveRunPaperInstrumentsSort.TOTALPNL.
        order (GetLiveRunPaperInstrumentsOrder | Unset):  Default:
            GetLiveRunPaperInstrumentsOrder.DESC.
        currency (str | Unset):
        instrument (str | Unset):  Example: BTC/USDT,ETH/USDT.
        open_ (bool | Unset):
        min_trades (int | Unset):
        windows (str | Unset):  Example: 1h,24h.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperInstrumentList | ResponseError
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
            sort=sort,
            order=order,
            currency=currency,
            instrument=instrument,
            open_=open_,
            min_trades=min_trades,
            windows=windows,
            limit=limit,
            cursor=cursor,
            if_none_match=if_none_match,
        )
    ).parsed

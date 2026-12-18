from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.exchange_listing_page import ExchangeListingPage
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.list_exchange_listings_segment import ListExchangeListingsSegment
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    exchange_id: str,
    *,
    segment: ListExchangeListingsSegment | Unset = UNSET,
    kind: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_segment: str | Unset = UNSET
    if not isinstance(segment, Unset):
        json_segment = segment.value

    params["segment"] = json_segment

    params["kind"] = kind

    params["symbol"] = symbol

    params["sinceMs"] = since_ms

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/listings/{exchange_id}".format(
            exchange_id=quote(str(exchange_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ExchangeListingPage | InsufficientScopeError | ResponseError | None:
    if response.status_code == 200:
        response_200 = ExchangeListingPage.from_dict(response.json())

        return response_200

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
) -> Response[ExchangeListingPage | InsufficientScopeError | ResponseError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    exchange_id: str,
    *,
    client: AuthenticatedClient,
    segment: ListExchangeListingsSegment | Unset = UNSET,
    kind: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[ExchangeListingPage | InsufficientScopeError | ResponseError]:
    """What happened to an exchange's instruments

     The new listings of an exchange and what has happened to its instruments since: first seen in the
    exchange's list, open for trading, halted, trading again, removed. One line of events, newest first,
    a page
    at a time.

    **Your plan sets how old an event has to be.** An event is in the answer once its time is at least
    your
    plan's delay behind the clock. The answer says that delay (`delaySeconds`) and the last moment an
    event may
    have to be in it (`visibleUntilMs`); an event after it is in no page and in no count, because the
    answer
    has none. `GET /account` carries the same delay as `listingDelaySeconds`; it depends on your plan
    and may change, so read it
    rather than assume it. See the **[exchange listings guide](https://github.com/QTSurfer/qtsurfer-
    api/blob/main/docs/exchange_listings.md)**.

    **The time of an event is when the platform saw it**, `atMs`, in epoch milliseconds, never the
    exchange's
    own. An event of an instrument taken from the exchange's past has `origin: historical`; one the
    platform
    saw happen has `origin: detected`. `precisionMs` says how far from `atMs` it may really have
    happened: up to
    that much earlier for a `detected` event, up to that much later for a `historical` one, whose `atMs`
    is the
    open time of the instrument's first candle.

    **Follow an exchange by asking again.** An event is recorded a little after it happens, and the
    platform may
    add events from an exchange's past, so a new event can carry a time older than the newest one you
    hold. Ask
    with `sinceMs` a few minutes before the `atMs` of your newest event, and skip the events you already
    have: the
    same `exchange`, `segment`, `symbol`, `kind` and `atMs`. An event that is not yet old enough for
    your plan is
    in no answer until it is.

    **Paging.** `_links.next` is present only when there is another page, and carries the cursor and
    every
    filter of this request. A cursor that is not one this route gave is refused with `400`.

    Available with the `exchanges:read` scope. An exchange the platform does not carry is refused with
    `400`,
    as in `GET /exchange/{exchangeId}/instruments`.

    Args:
        exchange_id (str):  Example: binance.
        segment (ListExchangeListingsSegment | Unset):
        kind (str | Unset):
        symbol (str | Unset):
        since_ms (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExchangeListingPage | InsufficientScopeError | ResponseError]
    """

    kwargs = _get_kwargs(
        exchange_id=exchange_id,
        segment=segment,
        kind=kind,
        symbol=symbol,
        since_ms=since_ms,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    exchange_id: str,
    *,
    client: AuthenticatedClient,
    segment: ListExchangeListingsSegment | Unset = UNSET,
    kind: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> ExchangeListingPage | InsufficientScopeError | ResponseError | None:
    """What happened to an exchange's instruments

     The new listings of an exchange and what has happened to its instruments since: first seen in the
    exchange's list, open for trading, halted, trading again, removed. One line of events, newest first,
    a page
    at a time.

    **Your plan sets how old an event has to be.** An event is in the answer once its time is at least
    your
    plan's delay behind the clock. The answer says that delay (`delaySeconds`) and the last moment an
    event may
    have to be in it (`visibleUntilMs`); an event after it is in no page and in no count, because the
    answer
    has none. `GET /account` carries the same delay as `listingDelaySeconds`; it depends on your plan
    and may change, so read it
    rather than assume it. See the **[exchange listings guide](https://github.com/QTSurfer/qtsurfer-
    api/blob/main/docs/exchange_listings.md)**.

    **The time of an event is when the platform saw it**, `atMs`, in epoch milliseconds, never the
    exchange's
    own. An event of an instrument taken from the exchange's past has `origin: historical`; one the
    platform
    saw happen has `origin: detected`. `precisionMs` says how far from `atMs` it may really have
    happened: up to
    that much earlier for a `detected` event, up to that much later for a `historical` one, whose `atMs`
    is the
    open time of the instrument's first candle.

    **Follow an exchange by asking again.** An event is recorded a little after it happens, and the
    platform may
    add events from an exchange's past, so a new event can carry a time older than the newest one you
    hold. Ask
    with `sinceMs` a few minutes before the `atMs` of your newest event, and skip the events you already
    have: the
    same `exchange`, `segment`, `symbol`, `kind` and `atMs`. An event that is not yet old enough for
    your plan is
    in no answer until it is.

    **Paging.** `_links.next` is present only when there is another page, and carries the cursor and
    every
    filter of this request. A cursor that is not one this route gave is refused with `400`.

    Available with the `exchanges:read` scope. An exchange the platform does not carry is refused with
    `400`,
    as in `GET /exchange/{exchangeId}/instruments`.

    Args:
        exchange_id (str):  Example: binance.
        segment (ListExchangeListingsSegment | Unset):
        kind (str | Unset):
        symbol (str | Unset):
        since_ms (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExchangeListingPage | InsufficientScopeError | ResponseError
    """

    return sync_detailed(
        exchange_id=exchange_id,
        client=client,
        segment=segment,
        kind=kind,
        symbol=symbol,
        since_ms=since_ms,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    exchange_id: str,
    *,
    client: AuthenticatedClient,
    segment: ListExchangeListingsSegment | Unset = UNSET,
    kind: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[ExchangeListingPage | InsufficientScopeError | ResponseError]:
    """What happened to an exchange's instruments

     The new listings of an exchange and what has happened to its instruments since: first seen in the
    exchange's list, open for trading, halted, trading again, removed. One line of events, newest first,
    a page
    at a time.

    **Your plan sets how old an event has to be.** An event is in the answer once its time is at least
    your
    plan's delay behind the clock. The answer says that delay (`delaySeconds`) and the last moment an
    event may
    have to be in it (`visibleUntilMs`); an event after it is in no page and in no count, because the
    answer
    has none. `GET /account` carries the same delay as `listingDelaySeconds`; it depends on your plan
    and may change, so read it
    rather than assume it. See the **[exchange listings guide](https://github.com/QTSurfer/qtsurfer-
    api/blob/main/docs/exchange_listings.md)**.

    **The time of an event is when the platform saw it**, `atMs`, in epoch milliseconds, never the
    exchange's
    own. An event of an instrument taken from the exchange's past has `origin: historical`; one the
    platform
    saw happen has `origin: detected`. `precisionMs` says how far from `atMs` it may really have
    happened: up to
    that much earlier for a `detected` event, up to that much later for a `historical` one, whose `atMs`
    is the
    open time of the instrument's first candle.

    **Follow an exchange by asking again.** An event is recorded a little after it happens, and the
    platform may
    add events from an exchange's past, so a new event can carry a time older than the newest one you
    hold. Ask
    with `sinceMs` a few minutes before the `atMs` of your newest event, and skip the events you already
    have: the
    same `exchange`, `segment`, `symbol`, `kind` and `atMs`. An event that is not yet old enough for
    your plan is
    in no answer until it is.

    **Paging.** `_links.next` is present only when there is another page, and carries the cursor and
    every
    filter of this request. A cursor that is not one this route gave is refused with `400`.

    Available with the `exchanges:read` scope. An exchange the platform does not carry is refused with
    `400`,
    as in `GET /exchange/{exchangeId}/instruments`.

    Args:
        exchange_id (str):  Example: binance.
        segment (ListExchangeListingsSegment | Unset):
        kind (str | Unset):
        symbol (str | Unset):
        since_ms (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExchangeListingPage | InsufficientScopeError | ResponseError]
    """

    kwargs = _get_kwargs(
        exchange_id=exchange_id,
        segment=segment,
        kind=kind,
        symbol=symbol,
        since_ms=since_ms,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    exchange_id: str,
    *,
    client: AuthenticatedClient,
    segment: ListExchangeListingsSegment | Unset = UNSET,
    kind: str | Unset = UNSET,
    symbol: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> ExchangeListingPage | InsufficientScopeError | ResponseError | None:
    """What happened to an exchange's instruments

     The new listings of an exchange and what has happened to its instruments since: first seen in the
    exchange's list, open for trading, halted, trading again, removed. One line of events, newest first,
    a page
    at a time.

    **Your plan sets how old an event has to be.** An event is in the answer once its time is at least
    your
    plan's delay behind the clock. The answer says that delay (`delaySeconds`) and the last moment an
    event may
    have to be in it (`visibleUntilMs`); an event after it is in no page and in no count, because the
    answer
    has none. `GET /account` carries the same delay as `listingDelaySeconds`; it depends on your plan
    and may change, so read it
    rather than assume it. See the **[exchange listings guide](https://github.com/QTSurfer/qtsurfer-
    api/blob/main/docs/exchange_listings.md)**.

    **The time of an event is when the platform saw it**, `atMs`, in epoch milliseconds, never the
    exchange's
    own. An event of an instrument taken from the exchange's past has `origin: historical`; one the
    platform
    saw happen has `origin: detected`. `precisionMs` says how far from `atMs` it may really have
    happened: up to
    that much earlier for a `detected` event, up to that much later for a `historical` one, whose `atMs`
    is the
    open time of the instrument's first candle.

    **Follow an exchange by asking again.** An event is recorded a little after it happens, and the
    platform may
    add events from an exchange's past, so a new event can carry a time older than the newest one you
    hold. Ask
    with `sinceMs` a few minutes before the `atMs` of your newest event, and skip the events you already
    have: the
    same `exchange`, `segment`, `symbol`, `kind` and `atMs`. An event that is not yet old enough for
    your plan is
    in no answer until it is.

    **Paging.** `_links.next` is present only when there is another page, and carries the cursor and
    every
    filter of this request. A cursor that is not one this route gave is refused with `400`.

    Available with the `exchanges:read` scope. An exchange the platform does not carry is refused with
    `400`,
    as in `GET /exchange/{exchangeId}/instruments`.

    Args:
        exchange_id (str):  Example: binance.
        segment (ListExchangeListingsSegment | Unset):
        kind (str | Unset):
        symbol (str | Unset):
        since_ms (int | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExchangeListingPage | InsufficientScopeError | ResponseError
    """

    return (
        await asyncio_detailed(
            exchange_id=exchange_id,
            client=client,
            segment=segment,
            kind=kind,
            symbol=symbol,
            since_ms=since_ms,
            cursor=cursor,
            limit=limit,
        )
    ).parsed

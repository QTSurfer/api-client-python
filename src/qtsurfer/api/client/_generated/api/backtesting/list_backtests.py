from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.backtest_kind import BacktestKind
from ...models.backtest_list import BacktestList
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    kind: BacktestKind | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind.value

    params["kind"] = json_kind

    params["strategyId"] = strategy_id

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/backtests",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BacktestList | InsufficientScopeError | ResponseError | None:
    if response.status_code == 200:
        response_200 = BacktestList.from_dict(response.json())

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
) -> Response[BacktestList | InsufficientScopeError | ResponseError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    kind: BacktestKind | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[BacktestList | InsufficientScopeError | ResponseError]:
    """List your backtests and sweeps

     Your own backtests, sweeps and sweep groups whose result can still be read, the last one
    submitted first. `kind` and `strategyId` narrow the list.

    **What is in it.** One entry per submit. The sweeps a group makes, one per dataset, belong
    to the group and are not listed; `prepare` requests are not either. A job leaves the list
    when its result expires, so what is listed can be opened with its `_links.result.href`.
    Submitting again a job that is still there answers the same id and changes nothing in the
    list; one that is run again, after it failed or expired, moves to its new `createdAt`.
    Jobs submitted before this list existed are not in it.

    **Status.** `status` uses one vocabulary for the three kinds, the `state.status` of a
    backtest. A sweep or a group that ended `PARTIAL` or `CANCELLED` is `Aborted`; its own
    result says which.

    **Pages.** Follow `_links.next.href` while it is there; the last page has no `_links`.

    Args:
        kind (BacktestKind | Unset): What was submitted: `backtest`, one run (`execute`); `sweep`,
            a parameter sweep (`executeSweep`), walk-forward included; `group`, a sweep over several
            datasets (`executeSweepGroup`).
        strategy_id (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BacktestList | InsufficientScopeError | ResponseError]
    """

    kwargs = _get_kwargs(
        kind=kind,
        strategy_id=strategy_id,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    kind: BacktestKind | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> BacktestList | InsufficientScopeError | ResponseError | None:
    """List your backtests and sweeps

     Your own backtests, sweeps and sweep groups whose result can still be read, the last one
    submitted first. `kind` and `strategyId` narrow the list.

    **What is in it.** One entry per submit. The sweeps a group makes, one per dataset, belong
    to the group and are not listed; `prepare` requests are not either. A job leaves the list
    when its result expires, so what is listed can be opened with its `_links.result.href`.
    Submitting again a job that is still there answers the same id and changes nothing in the
    list; one that is run again, after it failed or expired, moves to its new `createdAt`.
    Jobs submitted before this list existed are not in it.

    **Status.** `status` uses one vocabulary for the three kinds, the `state.status` of a
    backtest. A sweep or a group that ended `PARTIAL` or `CANCELLED` is `Aborted`; its own
    result says which.

    **Pages.** Follow `_links.next.href` while it is there; the last page has no `_links`.

    Args:
        kind (BacktestKind | Unset): What was submitted: `backtest`, one run (`execute`); `sweep`,
            a parameter sweep (`executeSweep`), walk-forward included; `group`, a sweep over several
            datasets (`executeSweepGroup`).
        strategy_id (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BacktestList | InsufficientScopeError | ResponseError
    """

    return sync_detailed(
        client=client,
        kind=kind,
        strategy_id=strategy_id,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    kind: BacktestKind | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[BacktestList | InsufficientScopeError | ResponseError]:
    """List your backtests and sweeps

     Your own backtests, sweeps and sweep groups whose result can still be read, the last one
    submitted first. `kind` and `strategyId` narrow the list.

    **What is in it.** One entry per submit. The sweeps a group makes, one per dataset, belong
    to the group and are not listed; `prepare` requests are not either. A job leaves the list
    when its result expires, so what is listed can be opened with its `_links.result.href`.
    Submitting again a job that is still there answers the same id and changes nothing in the
    list; one that is run again, after it failed or expired, moves to its new `createdAt`.
    Jobs submitted before this list existed are not in it.

    **Status.** `status` uses one vocabulary for the three kinds, the `state.status` of a
    backtest. A sweep or a group that ended `PARTIAL` or `CANCELLED` is `Aborted`; its own
    result says which.

    **Pages.** Follow `_links.next.href` while it is there; the last page has no `_links`.

    Args:
        kind (BacktestKind | Unset): What was submitted: `backtest`, one run (`execute`); `sweep`,
            a parameter sweep (`executeSweep`), walk-forward included; `group`, a sweep over several
            datasets (`executeSweepGroup`).
        strategy_id (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BacktestList | InsufficientScopeError | ResponseError]
    """

    kwargs = _get_kwargs(
        kind=kind,
        strategy_id=strategy_id,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    kind: BacktestKind | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> BacktestList | InsufficientScopeError | ResponseError | None:
    """List your backtests and sweeps

     Your own backtests, sweeps and sweep groups whose result can still be read, the last one
    submitted first. `kind` and `strategyId` narrow the list.

    **What is in it.** One entry per submit. The sweeps a group makes, one per dataset, belong
    to the group and are not listed; `prepare` requests are not either. A job leaves the list
    when its result expires, so what is listed can be opened with its `_links.result.href`.
    Submitting again a job that is still there answers the same id and changes nothing in the
    list; one that is run again, after it failed or expired, moves to its new `createdAt`.
    Jobs submitted before this list existed are not in it.

    **Status.** `status` uses one vocabulary for the three kinds, the `state.status` of a
    backtest. A sweep or a group that ended `PARTIAL` or `CANCELLED` is `Aborted`; its own
    result says which.

    **Pages.** Follow `_links.next.href` while it is there; the last page has no `_links`.

    Args:
        kind (BacktestKind | Unset): What was submitted: `backtest`, one run (`execute`); `sweep`,
            a parameter sweep (`executeSweep`), walk-forward included; `group`, a sweep over several
            datasets (`executeSweepGroup`).
        strategy_id (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BacktestList | InsufficientScopeError | ResponseError
    """

    return (
        await asyncio_detailed(
            client=client,
            kind=kind,
            strategy_id=strategy_id,
            limit=limit,
            cursor=cursor,
        )
    ).parsed

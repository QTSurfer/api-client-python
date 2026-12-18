from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_live_paper_curves_across_runs_group_by import GetLivePaperCurvesAcrossRunsGroupBy
from ...models.get_live_paper_curves_across_runs_interval import GetLivePaperCurvesAcrossRunsInterval
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.live_paper_curves_across_runs import LivePaperCurvesAcrossRuns
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    group_by: GetLivePaperCurvesAcrossRunsGroupBy | Unset = GetLivePaperCurvesAcrossRunsGroupBy.CURRENCY,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    interval: GetLivePaperCurvesAcrossRunsInterval | Unset = GetLivePaperCurvesAcrossRunsInterval.VALUE_0,
    from_ms: int | Unset = UNSET,
    until_ms: int | Unset = UNSET,
    points: int | Unset = 50,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_none_match, Unset):
        headers["If-None-Match"] = if_none_match

    params: dict[str, Any] = {}

    json_group_by: str | Unset = UNSET
    if not isinstance(group_by, Unset):
        json_group_by = group_by.value

    params["groupBy"] = json_group_by

    params["runId"] = run_id

    params["strategyId"] = strategy_id

    params["state"] = state

    params["sinceMs"] = since_ms

    params["currency"] = currency

    json_interval: str | Unset = UNSET
    if not isinstance(interval, Unset):
        json_interval = interval.value

    params["interval"] = json_interval

    params["fromMs"] = from_ms

    params["untilMs"] = until_ms

    params["points"] = points

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/paper/equity",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InsufficientScopeError | LivePaperCurvesAcrossRuns | ResponseError | None:
    if response.status_code == 200:
        response_200 = LivePaperCurvesAcrossRuns.from_dict(response.json())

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
) -> Response[Any | InsufficientScopeError | LivePaperCurvesAcrossRuns | ResponseError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    group_by: GetLivePaperCurvesAcrossRunsGroupBy | Unset = GetLivePaperCurvesAcrossRunsGroupBy.CURRENCY,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    interval: GetLivePaperCurvesAcrossRunsInterval | Unset = GetLivePaperCurvesAcrossRunsInterval.VALUE_0,
    from_ms: int | Unset = UNSET,
    until_ms: int | Unset = UNSET,
    points: int | Unset = 50,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperCurvesAcrossRuns | ResponseError]:
    """Read the curves of your paper runs

     The curves of your paper runs in one read, with the filters of `GET /live/paper/summary`.

    - `groupBy=currency` (the default): per quote currency, the PnL of every account in it added
      on the platform's grid of `interval` (`1h` or `1d`, aligned to UTC), each interval as in
      `GET /live/{runId}/paper/pnl`. Accounts are added by their PnL, never by their equity: a run
      that starts later adds nothing until it has gained or lost. `initialFunding` is the funding
      of the accounts added, for whoever wants an equity line. `fromMs` and `untilMs` bound the
      grid; by default it ends just after the latest point and starts a while before, never
      before the first run selected started. More intervals than one request holds, or too many
      accounts over too many intervals, is a `400`: narrow it.
    - `groupBy=account`: one small curve per account, its equity at no more than `points` points
      (`[epochMs, equity]`, oldest first, the last one the account's latest), paged as
      `GET /live/paper/accounts` is: same order, same cursor.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed.

    Args:
        group_by (GetLivePaperCurvesAcrossRunsGroupBy | Unset):  Default:
            GetLivePaperCurvesAcrossRunsGroupBy.CURRENCY.
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        interval (GetLivePaperCurvesAcrossRunsInterval | Unset):  Default:
            GetLivePaperCurvesAcrossRunsInterval.VALUE_0.
        from_ms (int | Unset):
        until_ms (int | Unset):
        points (int | Unset):  Default: 50.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperCurvesAcrossRuns | ResponseError]
    """

    kwargs = _get_kwargs(
        group_by=group_by,
        run_id=run_id,
        strategy_id=strategy_id,
        state=state,
        since_ms=since_ms,
        currency=currency,
        interval=interval,
        from_ms=from_ms,
        until_ms=until_ms,
        points=points,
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
    group_by: GetLivePaperCurvesAcrossRunsGroupBy | Unset = GetLivePaperCurvesAcrossRunsGroupBy.CURRENCY,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    interval: GetLivePaperCurvesAcrossRunsInterval | Unset = GetLivePaperCurvesAcrossRunsInterval.VALUE_0,
    from_ms: int | Unset = UNSET,
    until_ms: int | Unset = UNSET,
    points: int | Unset = 50,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperCurvesAcrossRuns | ResponseError | None:
    """Read the curves of your paper runs

     The curves of your paper runs in one read, with the filters of `GET /live/paper/summary`.

    - `groupBy=currency` (the default): per quote currency, the PnL of every account in it added
      on the platform's grid of `interval` (`1h` or `1d`, aligned to UTC), each interval as in
      `GET /live/{runId}/paper/pnl`. Accounts are added by their PnL, never by their equity: a run
      that starts later adds nothing until it has gained or lost. `initialFunding` is the funding
      of the accounts added, for whoever wants an equity line. `fromMs` and `untilMs` bound the
      grid; by default it ends just after the latest point and starts a while before, never
      before the first run selected started. More intervals than one request holds, or too many
      accounts over too many intervals, is a `400`: narrow it.
    - `groupBy=account`: one small curve per account, its equity at no more than `points` points
      (`[epochMs, equity]`, oldest first, the last one the account's latest), paged as
      `GET /live/paper/accounts` is: same order, same cursor.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed.

    Args:
        group_by (GetLivePaperCurvesAcrossRunsGroupBy | Unset):  Default:
            GetLivePaperCurvesAcrossRunsGroupBy.CURRENCY.
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        interval (GetLivePaperCurvesAcrossRunsInterval | Unset):  Default:
            GetLivePaperCurvesAcrossRunsInterval.VALUE_0.
        from_ms (int | Unset):
        until_ms (int | Unset):
        points (int | Unset):  Default: 50.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperCurvesAcrossRuns | ResponseError
    """

    return sync_detailed(
        client=client,
        group_by=group_by,
        run_id=run_id,
        strategy_id=strategy_id,
        state=state,
        since_ms=since_ms,
        currency=currency,
        interval=interval,
        from_ms=from_ms,
        until_ms=until_ms,
        points=points,
        limit=limit,
        cursor=cursor,
        if_none_match=if_none_match,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    group_by: GetLivePaperCurvesAcrossRunsGroupBy | Unset = GetLivePaperCurvesAcrossRunsGroupBy.CURRENCY,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    interval: GetLivePaperCurvesAcrossRunsInterval | Unset = GetLivePaperCurvesAcrossRunsInterval.VALUE_0,
    from_ms: int | Unset = UNSET,
    until_ms: int | Unset = UNSET,
    points: int | Unset = 50,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperCurvesAcrossRuns | ResponseError]:
    """Read the curves of your paper runs

     The curves of your paper runs in one read, with the filters of `GET /live/paper/summary`.

    - `groupBy=currency` (the default): per quote currency, the PnL of every account in it added
      on the platform's grid of `interval` (`1h` or `1d`, aligned to UTC), each interval as in
      `GET /live/{runId}/paper/pnl`. Accounts are added by their PnL, never by their equity: a run
      that starts later adds nothing until it has gained or lost. `initialFunding` is the funding
      of the accounts added, for whoever wants an equity line. `fromMs` and `untilMs` bound the
      grid; by default it ends just after the latest point and starts a while before, never
      before the first run selected started. More intervals than one request holds, or too many
      accounts over too many intervals, is a `400`: narrow it.
    - `groupBy=account`: one small curve per account, its equity at no more than `points` points
      (`[epochMs, equity]`, oldest first, the last one the account's latest), paged as
      `GET /live/paper/accounts` is: same order, same cursor.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed.

    Args:
        group_by (GetLivePaperCurvesAcrossRunsGroupBy | Unset):  Default:
            GetLivePaperCurvesAcrossRunsGroupBy.CURRENCY.
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        interval (GetLivePaperCurvesAcrossRunsInterval | Unset):  Default:
            GetLivePaperCurvesAcrossRunsInterval.VALUE_0.
        from_ms (int | Unset):
        until_ms (int | Unset):
        points (int | Unset):  Default: 50.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperCurvesAcrossRuns | ResponseError]
    """

    kwargs = _get_kwargs(
        group_by=group_by,
        run_id=run_id,
        strategy_id=strategy_id,
        state=state,
        since_ms=since_ms,
        currency=currency,
        interval=interval,
        from_ms=from_ms,
        until_ms=until_ms,
        points=points,
        limit=limit,
        cursor=cursor,
        if_none_match=if_none_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    group_by: GetLivePaperCurvesAcrossRunsGroupBy | Unset = GetLivePaperCurvesAcrossRunsGroupBy.CURRENCY,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    interval: GetLivePaperCurvesAcrossRunsInterval | Unset = GetLivePaperCurvesAcrossRunsInterval.VALUE_0,
    from_ms: int | Unset = UNSET,
    until_ms: int | Unset = UNSET,
    points: int | Unset = 50,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperCurvesAcrossRuns | ResponseError | None:
    """Read the curves of your paper runs

     The curves of your paper runs in one read, with the filters of `GET /live/paper/summary`.

    - `groupBy=currency` (the default): per quote currency, the PnL of every account in it added
      on the platform's grid of `interval` (`1h` or `1d`, aligned to UTC), each interval as in
      `GET /live/{runId}/paper/pnl`. Accounts are added by their PnL, never by their equity: a run
      that starts later adds nothing until it has gained or lost. `initialFunding` is the funding
      of the accounts added, for whoever wants an equity line. `fromMs` and `untilMs` bound the
      grid; by default it ends just after the latest point and starts a while before, never
      before the first run selected started. More intervals than one request holds, or too many
      accounts over too many intervals, is a `400`: narrow it.
    - `groupBy=account`: one small curve per account, its equity at no more than `points` points
      (`[epochMs, equity]`, oldest first, the last one the account's latest), paged as
      `GET /live/paper/accounts` is: same order, same cursor.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed.

    Args:
        group_by (GetLivePaperCurvesAcrossRunsGroupBy | Unset):  Default:
            GetLivePaperCurvesAcrossRunsGroupBy.CURRENCY.
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        interval (GetLivePaperCurvesAcrossRunsInterval | Unset):  Default:
            GetLivePaperCurvesAcrossRunsInterval.VALUE_0.
        from_ms (int | Unset):
        until_ms (int | Unset):
        points (int | Unset):  Default: 50.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperCurvesAcrossRuns | ResponseError
    """

    return (
        await asyncio_detailed(
            client=client,
            group_by=group_by,
            run_id=run_id,
            strategy_id=strategy_id,
            state=state,
            since_ms=since_ms,
            currency=currency,
            interval=interval,
            from_ms=from_ms,
            until_ms=until_ms,
            points=points,
            limit=limit,
            cursor=cursor,
            if_none_match=if_none_match,
        )
    ).parsed

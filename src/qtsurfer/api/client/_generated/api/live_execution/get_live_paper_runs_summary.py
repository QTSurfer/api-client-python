from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_live_paper_runs_summary_group_by import GetLivePaperRunsSummaryGroupBy
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.live_paper_runs_summary import LivePaperRunsSummary
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    group_by: GetLivePaperRunsSummaryGroupBy | Unset = GetLivePaperRunsSummaryGroupBy.RUN,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    limit: int | Unset = UNSET,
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

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/paper/summary",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InsufficientScopeError | LivePaperRunsSummary | ResponseError | None:
    if response.status_code == 200:
        response_200 = LivePaperRunsSummary.from_dict(response.json())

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
) -> Response[Any | InsufficientScopeError | LivePaperRunsSummary | ResponseError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    group_by: GetLivePaperRunsSummaryGroupBy | Unset = GetLivePaperRunsSummaryGroupBy.RUN,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperRunsSummary | ResponseError]:
    """Read the totals of your paper runs

     Your paper runs' totals per quote currency, grouped by `run` (the default), `strategy` (the
    accounts of a strategy's runs added) or `instrument` (an instrument added across runs), with
    the rules of `GET /live/{runId}/paper/summary`: never across currencies, ratios that do not
    add left out, `partial: true` when a value is missing. `groupBy=instrument` covers every run
    the filters select, however many.

    With `groupBy=run` each group is one run and has its `runInfo`, the same as in
    `GET /live/{runId}/paper`. A group of several runs (`strategy`) or an instrument has none.

    Filters: `runId`, `strategyId`, `state`, `sinceMs` (runs started at or after it) and
    `currency`. Only runs with a paper account (in `currency`, when it is given) are counted and
    listed, so `limit` counts the groups or items answered, no page is empty, and `_links.next`
    is there only while something is left. The answer carries an `ETag`; sent back in
    `If-None-Match` it gets `304` while nothing changed.

    Args:
        group_by (GetLivePaperRunsSummaryGroupBy | Unset):  Default:
            GetLivePaperRunsSummaryGroupBy.RUN.
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperRunsSummary | ResponseError]
    """

    kwargs = _get_kwargs(
        group_by=group_by,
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
    group_by: GetLivePaperRunsSummaryGroupBy | Unset = GetLivePaperRunsSummaryGroupBy.RUN,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperRunsSummary | ResponseError | None:
    """Read the totals of your paper runs

     Your paper runs' totals per quote currency, grouped by `run` (the default), `strategy` (the
    accounts of a strategy's runs added) or `instrument` (an instrument added across runs), with
    the rules of `GET /live/{runId}/paper/summary`: never across currencies, ratios that do not
    add left out, `partial: true` when a value is missing. `groupBy=instrument` covers every run
    the filters select, however many.

    With `groupBy=run` each group is one run and has its `runInfo`, the same as in
    `GET /live/{runId}/paper`. A group of several runs (`strategy`) or an instrument has none.

    Filters: `runId`, `strategyId`, `state`, `sinceMs` (runs started at or after it) and
    `currency`. Only runs with a paper account (in `currency`, when it is given) are counted and
    listed, so `limit` counts the groups or items answered, no page is empty, and `_links.next`
    is there only while something is left. The answer carries an `ETag`; sent back in
    `If-None-Match` it gets `304` while nothing changed.

    Args:
        group_by (GetLivePaperRunsSummaryGroupBy | Unset):  Default:
            GetLivePaperRunsSummaryGroupBy.RUN.
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperRunsSummary | ResponseError
    """

    return sync_detailed(
        client=client,
        group_by=group_by,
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
    group_by: GetLivePaperRunsSummaryGroupBy | Unset = GetLivePaperRunsSummaryGroupBy.RUN,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperRunsSummary | ResponseError]:
    """Read the totals of your paper runs

     Your paper runs' totals per quote currency, grouped by `run` (the default), `strategy` (the
    accounts of a strategy's runs added) or `instrument` (an instrument added across runs), with
    the rules of `GET /live/{runId}/paper/summary`: never across currencies, ratios that do not
    add left out, `partial: true` when a value is missing. `groupBy=instrument` covers every run
    the filters select, however many.

    With `groupBy=run` each group is one run and has its `runInfo`, the same as in
    `GET /live/{runId}/paper`. A group of several runs (`strategy`) or an instrument has none.

    Filters: `runId`, `strategyId`, `state`, `sinceMs` (runs started at or after it) and
    `currency`. Only runs with a paper account (in `currency`, when it is given) are counted and
    listed, so `limit` counts the groups or items answered, no page is empty, and `_links.next`
    is there only while something is left. The answer carries an `ETag`; sent back in
    `If-None-Match` it gets `304` while nothing changed.

    Args:
        group_by (GetLivePaperRunsSummaryGroupBy | Unset):  Default:
            GetLivePaperRunsSummaryGroupBy.RUN.
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperRunsSummary | ResponseError]
    """

    kwargs = _get_kwargs(
        group_by=group_by,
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
    group_by: GetLivePaperRunsSummaryGroupBy | Unset = GetLivePaperRunsSummaryGroupBy.RUN,
    run_id: str | Unset = UNSET,
    strategy_id: str | Unset = UNSET,
    state: str | Unset = UNSET,
    since_ms: int | Unset = UNSET,
    currency: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperRunsSummary | ResponseError | None:
    """Read the totals of your paper runs

     Your paper runs' totals per quote currency, grouped by `run` (the default), `strategy` (the
    accounts of a strategy's runs added) or `instrument` (an instrument added across runs), with
    the rules of `GET /live/{runId}/paper/summary`: never across currencies, ratios that do not
    add left out, `partial: true` when a value is missing. `groupBy=instrument` covers every run
    the filters select, however many.

    With `groupBy=run` each group is one run and has its `runInfo`, the same as in
    `GET /live/{runId}/paper`. A group of several runs (`strategy`) or an instrument has none.

    Filters: `runId`, `strategyId`, `state`, `sinceMs` (runs started at or after it) and
    `currency`. Only runs with a paper account (in `currency`, when it is given) are counted and
    listed, so `limit` counts the groups or items answered, no page is empty, and `_links.next`
    is there only while something is left. The answer carries an `ETag`; sent back in
    `If-None-Match` it gets `304` while nothing changed.

    Args:
        group_by (GetLivePaperRunsSummaryGroupBy | Unset):  Default:
            GetLivePaperRunsSummaryGroupBy.RUN.
        run_id (str | Unset):
        strategy_id (str | Unset):
        state (str | Unset):  Example: RUNNING.
        since_ms (int | Unset):
        currency (str | Unset):
        limit (int | Unset):
        cursor (str | Unset):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperRunsSummary | ResponseError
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
            limit=limit,
            cursor=cursor,
            if_none_match=if_none_match,
        )
    ).parsed

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.live_paper_summary import LivePaperSummary
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    run_id: str,
    *,
    windows: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_none_match, Unset):
        headers["If-None-Match"] = if_none_match

    params: dict[str, Any] = {}

    params["windows"] = windows

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/{run_id}/paper/summary".format(
            run_id=quote(str(run_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InsufficientScopeError | LivePaperSummary | ResponseError | None:
    if response.status_code == 200:
        response_200 = LivePaperSummary.from_dict(response.json())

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
) -> Response[Any | InsufficientScopeError | LivePaperSummary | ResponseError]:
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
    windows: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperSummary | ResponseError]:
    """Read a paper run's totals per currency

     The run's `accountMode` and one total per quote currency, the same shape for a shared
    account (`currency`) and for one account per instrument (`instrument`). Amounts of the
    accounts of one currency are added, those of different currencies never are. Ratios that do
    not add (Sharpe, Sortino, CAGR, drawdown) are given only when the total is one shared
    account, with its `equityKind` and `equityAtMs`. A total whose accounts do not all have a
    value now has no `unrealisedPnl` nor `totalPnl` and says `partial: true`.

    `windows` gives each total its PnL over each window (`pnl`): what was realised in it, and the
    total PnL now minus at its start.

    `runInfo` is the run's, the same as in `GET /live/{runId}/paper`.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        windows (str | Unset):  Example: 1h,24h.
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperSummary | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        windows=windows,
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
    windows: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperSummary | ResponseError | None:
    """Read a paper run's totals per currency

     The run's `accountMode` and one total per quote currency, the same shape for a shared
    account (`currency`) and for one account per instrument (`instrument`). Amounts of the
    accounts of one currency are added, those of different currencies never are. Ratios that do
    not add (Sharpe, Sortino, CAGR, drawdown) are given only when the total is one shared
    account, with its `equityKind` and `equityAtMs`. A total whose accounts do not all have a
    value now has no `unrealisedPnl` nor `totalPnl` and says `partial: true`.

    `windows` gives each total its PnL over each window (`pnl`): what was realised in it, and the
    total PnL now minus at its start.

    `runInfo` is the run's, the same as in `GET /live/{runId}/paper`.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        windows (str | Unset):  Example: 1h,24h.
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperSummary | ResponseError
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
        windows=windows,
        if_none_match=if_none_match,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient,
    windows: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaperSummary | ResponseError]:
    """Read a paper run's totals per currency

     The run's `accountMode` and one total per quote currency, the same shape for a shared
    account (`currency`) and for one account per instrument (`instrument`). Amounts of the
    accounts of one currency are added, those of different currencies never are. Ratios that do
    not add (Sharpe, Sortino, CAGR, drawdown) are given only when the total is one shared
    account, with its `equityKind` and `equityAtMs`. A total whose accounts do not all have a
    value now has no `unrealisedPnl` nor `totalPnl` and says `partial: true`.

    `windows` gives each total its PnL over each window (`pnl`): what was realised in it, and the
    total PnL now minus at its start.

    `runInfo` is the run's, the same as in `GET /live/{runId}/paper`.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        windows (str | Unset):  Example: 1h,24h.
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaperSummary | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        windows=windows,
        if_none_match=if_none_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    *,
    client: AuthenticatedClient,
    windows: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaperSummary | ResponseError | None:
    """Read a paper run's totals per currency

     The run's `accountMode` and one total per quote currency, the same shape for a shared
    account (`currency`) and for one account per instrument (`instrument`). Amounts of the
    accounts of one currency are added, those of different currencies never are. Ratios that do
    not add (Sharpe, Sortino, CAGR, drawdown) are given only when the total is one shared
    account, with its `equityKind` and `equityAtMs`. A total whose accounts do not all have a
    value now has no `unrealisedPnl` nor `totalPnl` and says `partial: true`.

    `windows` gives each total its PnL over each window (`pnl`): what was realised in it, and the
    total PnL now minus at its start.

    `runInfo` is the run's, the same as in `GET /live/{runId}/paper`.

    The answer carries an `ETag`; sent back in `If-None-Match` it gets `304` while nothing
    changed. Readable as `GET /live/{runId}/paper` is.

    Args:
        run_id (str):
        windows (str | Unset):  Example: 1h,24h.
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaperSummary | ResponseError
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
            windows=windows,
            if_none_match=if_none_match,
        )
    ).parsed

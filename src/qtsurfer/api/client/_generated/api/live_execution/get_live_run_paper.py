from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.live_paper import LivePaper
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    run_id: str,
    *,
    if_none_match: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_none_match, Unset):
        headers["If-None-Match"] = if_none_match

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/{run_id}/paper".format(
            run_id=quote(str(run_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InsufficientScopeError | LivePaper | ResponseError | None:
    if response.status_code == 200:
        response_200 = LivePaper.from_dict(response.json())

        return response_200

    if response.status_code == 304:
        response_304 = cast(Any, None)
        return response_304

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
) -> Response[Any | InsufficientScopeError | LivePaper | ResponseError]:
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
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaper | ResponseError]:
    """Read a run's paper trading

     The run's paper trading as last recorded: one entry per simulated account (one per quote
    currency the run trades — never added together), with its starting capital, current
    equity, realised PnL, open positions and KPIs. The KPIs are the same a backtest reports,
    computed over the trades closed so far.

    `equity` is the account's latest recorded value: at the last closed trade (`equityKind:
    equity`), or the last periodic mark-to-market while positions are open (`equityKind:
    mark`, taken periodically). Until either exists the account holds its
    starting capital.

    A run started with `accounts: instrument` has one account per instrument instead: each
    carries the `instrument` it is, with its own `initialFunding`, and none carries
    `instruments`. The accounts of such a run are never added together either.

    A position also says what it is worth: it is valued as it stands at its instrument's price
    in the account's latest mark, and its entry in `openPositions` carries `markPrice` (that
    price), `markedAtMs` (when) and `unrealisedPnl` (`base` times `markPrice`, minus `cost`).
    Only a position whose instrument was not in that mark (opened since) has none of the three,
    until the next one.
    The account says it for all its positions together: `unrealisedPnl` (their sum, `0` when it
    holds nothing) and `totalPnl` (with its `realisedPnl`); both are absent while any of its
    positions has no current mark.

    An account is shared by every instrument of its quote currency, so each account also says
    what it realised per instrument, in `instruments`: the trades, the realised PnL, its
    contribution as a percent of the account's starting capital, the position it holds, what
    that position is worth (`unrealisedPnl`, and `totalPnl` with the realised part) and its
    KPIs. It is exact for what was realised, and it is not how the instrument would have done
    on its own: its entries depended on what the others had locked from the same account.

    `runInfo` says what produced the run: the versions of the engine that have run it
    (`engineVersions`), the instant of the first data point its strategy was given
    (`firstDataAt`), the versions of the API and of this contract (`apiVersion`,
    `contractVersion`) and a fingerprint of its configuration (`configHash`). Each account says
    what it trades on in `effective`: its `emulator` and its `economy` (funding, fees, fee leg
    and percent to lock), with every default filled in. `engineVersions` and `firstDataAt` are
    left out for a run that was started before they were recorded, until it is started again,
    and `effective` can be missing from its accounts until then.

    Polling it costs nothing when nothing changed: the answer carries an `ETag`, and sent back in
    `If-None-Match` it gets `304` with no body. A stopped run's paper keeps being answered for as
    long as the run exists.

    Readable by the run's owner, and by anyone if the run is `public` and has reached the `live`
    stage. A run started without a `paper` block answers `404`.

    Args:
        run_id (str):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaper | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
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
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaper | ResponseError | None:
    """Read a run's paper trading

     The run's paper trading as last recorded: one entry per simulated account (one per quote
    currency the run trades — never added together), with its starting capital, current
    equity, realised PnL, open positions and KPIs. The KPIs are the same a backtest reports,
    computed over the trades closed so far.

    `equity` is the account's latest recorded value: at the last closed trade (`equityKind:
    equity`), or the last periodic mark-to-market while positions are open (`equityKind:
    mark`, taken periodically). Until either exists the account holds its
    starting capital.

    A run started with `accounts: instrument` has one account per instrument instead: each
    carries the `instrument` it is, with its own `initialFunding`, and none carries
    `instruments`. The accounts of such a run are never added together either.

    A position also says what it is worth: it is valued as it stands at its instrument's price
    in the account's latest mark, and its entry in `openPositions` carries `markPrice` (that
    price), `markedAtMs` (when) and `unrealisedPnl` (`base` times `markPrice`, minus `cost`).
    Only a position whose instrument was not in that mark (opened since) has none of the three,
    until the next one.
    The account says it for all its positions together: `unrealisedPnl` (their sum, `0` when it
    holds nothing) and `totalPnl` (with its `realisedPnl`); both are absent while any of its
    positions has no current mark.

    An account is shared by every instrument of its quote currency, so each account also says
    what it realised per instrument, in `instruments`: the trades, the realised PnL, its
    contribution as a percent of the account's starting capital, the position it holds, what
    that position is worth (`unrealisedPnl`, and `totalPnl` with the realised part) and its
    KPIs. It is exact for what was realised, and it is not how the instrument would have done
    on its own: its entries depended on what the others had locked from the same account.

    `runInfo` says what produced the run: the versions of the engine that have run it
    (`engineVersions`), the instant of the first data point its strategy was given
    (`firstDataAt`), the versions of the API and of this contract (`apiVersion`,
    `contractVersion`) and a fingerprint of its configuration (`configHash`). Each account says
    what it trades on in `effective`: its `emulator` and its `economy` (funding, fees, fee leg
    and percent to lock), with every default filled in. `engineVersions` and `firstDataAt` are
    left out for a run that was started before they were recorded, until it is started again,
    and `effective` can be missing from its accounts until then.

    Polling it costs nothing when nothing changed: the answer carries an `ETag`, and sent back in
    `If-None-Match` it gets `304` with no body. A stopped run's paper keeps being answered for as
    long as the run exists.

    Readable by the run's owner, and by anyone if the run is `public` and has reached the `live`
    stage. A run started without a `paper` block answers `404`.

    Args:
        run_id (str):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaper | ResponseError
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
        if_none_match=if_none_match,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | InsufficientScopeError | LivePaper | ResponseError]:
    """Read a run's paper trading

     The run's paper trading as last recorded: one entry per simulated account (one per quote
    currency the run trades — never added together), with its starting capital, current
    equity, realised PnL, open positions and KPIs. The KPIs are the same a backtest reports,
    computed over the trades closed so far.

    `equity` is the account's latest recorded value: at the last closed trade (`equityKind:
    equity`), or the last periodic mark-to-market while positions are open (`equityKind:
    mark`, taken periodically). Until either exists the account holds its
    starting capital.

    A run started with `accounts: instrument` has one account per instrument instead: each
    carries the `instrument` it is, with its own `initialFunding`, and none carries
    `instruments`. The accounts of such a run are never added together either.

    A position also says what it is worth: it is valued as it stands at its instrument's price
    in the account's latest mark, and its entry in `openPositions` carries `markPrice` (that
    price), `markedAtMs` (when) and `unrealisedPnl` (`base` times `markPrice`, minus `cost`).
    Only a position whose instrument was not in that mark (opened since) has none of the three,
    until the next one.
    The account says it for all its positions together: `unrealisedPnl` (their sum, `0` when it
    holds nothing) and `totalPnl` (with its `realisedPnl`); both are absent while any of its
    positions has no current mark.

    An account is shared by every instrument of its quote currency, so each account also says
    what it realised per instrument, in `instruments`: the trades, the realised PnL, its
    contribution as a percent of the account's starting capital, the position it holds, what
    that position is worth (`unrealisedPnl`, and `totalPnl` with the realised part) and its
    KPIs. It is exact for what was realised, and it is not how the instrument would have done
    on its own: its entries depended on what the others had locked from the same account.

    `runInfo` says what produced the run: the versions of the engine that have run it
    (`engineVersions`), the instant of the first data point its strategy was given
    (`firstDataAt`), the versions of the API and of this contract (`apiVersion`,
    `contractVersion`) and a fingerprint of its configuration (`configHash`). Each account says
    what it trades on in `effective`: its `emulator` and its `economy` (funding, fees, fee leg
    and percent to lock), with every default filled in. `engineVersions` and `firstDataAt` are
    left out for a run that was started before they were recorded, until it is started again,
    and `effective` can be missing from its accounts until then.

    Polling it costs nothing when nothing changed: the answer carries an `ETag`, and sent back in
    `If-None-Match` it gets `304` with no body. A stopped run's paper keeps being answered for as
    long as the run exists.

    Readable by the run's owner, and by anyone if the run is `public` and has reached the `live`
    stage. A run started without a `paper` block answers `404`.

    Args:
        run_id (str):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InsufficientScopeError | LivePaper | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        if_none_match=if_none_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    *,
    client: AuthenticatedClient,
    if_none_match: str | Unset = UNSET,
) -> Any | InsufficientScopeError | LivePaper | ResponseError | None:
    """Read a run's paper trading

     The run's paper trading as last recorded: one entry per simulated account (one per quote
    currency the run trades — never added together), with its starting capital, current
    equity, realised PnL, open positions and KPIs. The KPIs are the same a backtest reports,
    computed over the trades closed so far.

    `equity` is the account's latest recorded value: at the last closed trade (`equityKind:
    equity`), or the last periodic mark-to-market while positions are open (`equityKind:
    mark`, taken periodically). Until either exists the account holds its
    starting capital.

    A run started with `accounts: instrument` has one account per instrument instead: each
    carries the `instrument` it is, with its own `initialFunding`, and none carries
    `instruments`. The accounts of such a run are never added together either.

    A position also says what it is worth: it is valued as it stands at its instrument's price
    in the account's latest mark, and its entry in `openPositions` carries `markPrice` (that
    price), `markedAtMs` (when) and `unrealisedPnl` (`base` times `markPrice`, minus `cost`).
    Only a position whose instrument was not in that mark (opened since) has none of the three,
    until the next one.
    The account says it for all its positions together: `unrealisedPnl` (their sum, `0` when it
    holds nothing) and `totalPnl` (with its `realisedPnl`); both are absent while any of its
    positions has no current mark.

    An account is shared by every instrument of its quote currency, so each account also says
    what it realised per instrument, in `instruments`: the trades, the realised PnL, its
    contribution as a percent of the account's starting capital, the position it holds, what
    that position is worth (`unrealisedPnl`, and `totalPnl` with the realised part) and its
    KPIs. It is exact for what was realised, and it is not how the instrument would have done
    on its own: its entries depended on what the others had locked from the same account.

    `runInfo` says what produced the run: the versions of the engine that have run it
    (`engineVersions`), the instant of the first data point its strategy was given
    (`firstDataAt`), the versions of the API and of this contract (`apiVersion`,
    `contractVersion`) and a fingerprint of its configuration (`configHash`). Each account says
    what it trades on in `effective`: its `emulator` and its `economy` (funding, fees, fee leg
    and percent to lock), with every default filled in. `engineVersions` and `firstDataAt` are
    left out for a run that was started before they were recorded, until it is started again,
    and `effective` can be missing from its accounts until then.

    Polling it costs nothing when nothing changed: the answer carries an `ETag`, and sent back in
    `If-None-Match` it gets `304` with no body. A stopped run's paper keeps being answered for as
    long as the run exists.

    Readable by the run's owner, and by anyone if the run is `public` and has reached the `live`
    stage. A run started without a `paper` block answers `404`.

    Args:
        run_id (str):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InsufficientScopeError | LivePaper | ResponseError
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
            if_none_match=if_none_match,
        )
    ).parsed

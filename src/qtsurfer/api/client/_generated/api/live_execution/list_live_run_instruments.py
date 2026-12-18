from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.live_instrument_page import LiveInstrumentPage
from ...models.response_error import ResponseError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    run_id: str,
    *,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/{run_id}/instruments".format(
            run_id=quote(str(run_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> InsufficientScopeError | LiveInstrumentPage | ResponseError | None:
    if response.status_code == 200:
        response_200 = LiveInstrumentPage.from_dict(response.json())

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
) -> Response[InsufficientScopeError | LiveInstrumentPage | ResponseError]:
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
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[InsufficientScopeError | LiveInstrumentPage | ResponseError]:
    """List the instruments a run of yours reads or has read

     One entry per instrument the run reads or has read, those it reads now first, then the most recent
    first. Each
    brings together what is known of it: its `symbol`, the `name` a signal-channel notice gave it, its
    `source`, how
    its latest attachment stands (`attachment`), when the oldest and the newest of its signals still
    retained were
    produced (`firstSignalAtMs`, `lastSignalAtMs`; absent when none are) and, for a paper run, what was
    closed in it
    (`paper`). On a run that records signals, `attachment` also says how its recording ended. The run's
    owner only.

    Args:
        run_id (str):
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InsufficientScopeError | LiveInstrumentPage | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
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
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> InsufficientScopeError | LiveInstrumentPage | ResponseError | None:
    """List the instruments a run of yours reads or has read

     One entry per instrument the run reads or has read, those it reads now first, then the most recent
    first. Each
    brings together what is known of it: its `symbol`, the `name` a signal-channel notice gave it, its
    `source`, how
    its latest attachment stands (`attachment`), when the oldest and the newest of its signals still
    retained were
    produced (`firstSignalAtMs`, `lastSignalAtMs`; absent when none are) and, for a paper run, what was
    closed in it
    (`paper`). On a run that records signals, `attachment` also says how its recording ended. The run's
    owner only.

    Args:
        run_id (str):
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InsufficientScopeError | LiveInstrumentPage | ResponseError
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> Response[InsufficientScopeError | LiveInstrumentPage | ResponseError]:
    """List the instruments a run of yours reads or has read

     One entry per instrument the run reads or has read, those it reads now first, then the most recent
    first. Each
    brings together what is known of it: its `symbol`, the `name` a signal-channel notice gave it, its
    `source`, how
    its latest attachment stands (`attachment`), when the oldest and the newest of its signals still
    retained were
    produced (`firstSignalAtMs`, `lastSignalAtMs`; absent when none are) and, for a paper run, what was
    closed in it
    (`paper`). On a run that records signals, `attachment` also says how its recording ended. The run's
    owner only.

    Args:
        run_id (str):
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InsufficientScopeError | LiveInstrumentPage | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
) -> InsufficientScopeError | LiveInstrumentPage | ResponseError | None:
    """List the instruments a run of yours reads or has read

     One entry per instrument the run reads or has read, those it reads now first, then the most recent
    first. Each
    brings together what is known of it: its `symbol`, the `name` a signal-channel notice gave it, its
    `source`, how
    its latest attachment stands (`attachment`), when the oldest and the newest of its signals still
    retained were
    produced (`firstSignalAtMs`, `lastSignalAtMs`; absent when none are) and, for a paper run, what was
    closed in it
    (`paper`). On a run that records signals, `attachment` also says how its recording ended. The run's
    owner only.

    Args:
        run_id (str):
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InsufficientScopeError | LiveInstrumentPage | ResponseError
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
            cursor=cursor,
            limit=limit,
        )
    ).parsed

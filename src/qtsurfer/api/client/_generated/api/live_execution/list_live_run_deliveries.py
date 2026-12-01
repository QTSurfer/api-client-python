from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.response_error import ResponseError
from ...models.signal_delivery_page import SignalDeliveryPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    run_id: str,
    *,
    status: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["status"] = status

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/{run_id}/deliveries".format(
            run_id=quote(str(run_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> InsufficientScopeError | ResponseError | SignalDeliveryPage | None:
    if response.status_code == 200:
        response_200 = SignalDeliveryPage.from_dict(response.json())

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
) -> Response[InsufficientScopeError | ResponseError | SignalDeliveryPage]:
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
    status: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> Response[InsufficientScopeError | ResponseError | SignalDeliveryPage]:
    """List what a run of yours received

     Every notice due to this run, across every subscription and channel that feeds it, most recent
    first, with
    what its delivery did and the `subscriptionId`, `channelId` and `channelName` it came through. Each
    delivery is
    read as in `GET /signals/subscriptions/{subscriptionId}/deliveries`: the same statuses and reasons,
    and the
    notice's `source` and `data` from `dueAtMs` on. Readable by the run's owner only, whatever its
    visibility.

    Args:
        run_id (str):
        status (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InsufficientScopeError | ResponseError | SignalDeliveryPage]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        status=status,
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
    status: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> InsufficientScopeError | ResponseError | SignalDeliveryPage | None:
    """List what a run of yours received

     Every notice due to this run, across every subscription and channel that feeds it, most recent
    first, with
    what its delivery did and the `subscriptionId`, `channelId` and `channelName` it came through. Each
    delivery is
    read as in `GET /signals/subscriptions/{subscriptionId}/deliveries`: the same statuses and reasons,
    and the
    notice's `source` and `data` from `dueAtMs` on. Readable by the run's owner only, whatever its
    visibility.

    Args:
        run_id (str):
        status (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InsufficientScopeError | ResponseError | SignalDeliveryPage
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
        status=status,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient,
    status: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> Response[InsufficientScopeError | ResponseError | SignalDeliveryPage]:
    """List what a run of yours received

     Every notice due to this run, across every subscription and channel that feeds it, most recent
    first, with
    what its delivery did and the `subscriptionId`, `channelId` and `channelName` it came through. Each
    delivery is
    read as in `GET /signals/subscriptions/{subscriptionId}/deliveries`: the same statuses and reasons,
    and the
    notice's `source` and `data` from `dueAtMs` on. Readable by the run's owner only, whatever its
    visibility.

    Args:
        run_id (str):
        status (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InsufficientScopeError | ResponseError | SignalDeliveryPage]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        status=status,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    *,
    client: AuthenticatedClient,
    status: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> InsufficientScopeError | ResponseError | SignalDeliveryPage | None:
    """List what a run of yours received

     Every notice due to this run, across every subscription and channel that feeds it, most recent
    first, with
    what its delivery did and the `subscriptionId`, `channelId` and `channelName` it came through. Each
    delivery is
    read as in `GET /signals/subscriptions/{subscriptionId}/deliveries`: the same statuses and reasons,
    and the
    notice's `source` and `data` from `dueAtMs` on. Readable by the run's owner only, whatever its
    visibility.

    Args:
        run_id (str):
        status (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InsufficientScopeError | ResponseError | SignalDeliveryPage
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
            status=status,
            cursor=cursor,
            limit=limit,
        )
    ).parsed

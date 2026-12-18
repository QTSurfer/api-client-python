from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.live_attachment_signals import LiveAttachmentSignals
from ...models.response_error import ResponseError
from ...types import Response


def _get_kwargs(
    run_id: str,
    attachment_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/live/{run_id}/attachments/{attachment_id}/signals".format(
            run_id=quote(str(run_id), safe=""),
            attachment_id=quote(str(attachment_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> InsufficientScopeError | LiveAttachmentSignals | ResponseError | None:
    if response.status_code == 200:
        response_200 = LiveAttachmentSignals.from_dict(response.json())

        return response_200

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
) -> Response[InsufficientScopeError | LiveAttachmentSignals | ResponseError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    run_id: str,
    attachment_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[InsufficientScopeError | LiveAttachmentSignals | ResponseError]:
    r"""Read the recording of an attachment's signals

     How the recording of one attachment stands and, once it is over, where to download its files. For a
    run
    started with `storeSignals`. The run's owner only, also for a `public` run.

    The download addresses are made when you read this and do not last: read it again to get new ones.
    The events
    file and the series file are two separate downloads; assume nothing about their addresses. What the
    files hold
    is in the \"Live execution\" guide, \"Recording the signals of an attachment\".

    Args:
        run_id (str):
        attachment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InsufficientScopeError | LiveAttachmentSignals | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        attachment_id=attachment_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    run_id: str,
    attachment_id: str,
    *,
    client: AuthenticatedClient,
) -> InsufficientScopeError | LiveAttachmentSignals | ResponseError | None:
    r"""Read the recording of an attachment's signals

     How the recording of one attachment stands and, once it is over, where to download its files. For a
    run
    started with `storeSignals`. The run's owner only, also for a `public` run.

    The download addresses are made when you read this and do not last: read it again to get new ones.
    The events
    file and the series file are two separate downloads; assume nothing about their addresses. What the
    files hold
    is in the \"Live execution\" guide, \"Recording the signals of an attachment\".

    Args:
        run_id (str):
        attachment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InsufficientScopeError | LiveAttachmentSignals | ResponseError
    """

    return sync_detailed(
        run_id=run_id,
        attachment_id=attachment_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    attachment_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[InsufficientScopeError | LiveAttachmentSignals | ResponseError]:
    r"""Read the recording of an attachment's signals

     How the recording of one attachment stands and, once it is over, where to download its files. For a
    run
    started with `storeSignals`. The run's owner only, also for a `public` run.

    The download addresses are made when you read this and do not last: read it again to get new ones.
    The events
    file and the series file are two separate downloads; assume nothing about their addresses. What the
    files hold
    is in the \"Live execution\" guide, \"Recording the signals of an attachment\".

    Args:
        run_id (str):
        attachment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InsufficientScopeError | LiveAttachmentSignals | ResponseError]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        attachment_id=attachment_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    attachment_id: str,
    *,
    client: AuthenticatedClient,
) -> InsufficientScopeError | LiveAttachmentSignals | ResponseError | None:
    r"""Read the recording of an attachment's signals

     How the recording of one attachment stands and, once it is over, where to download its files. For a
    run
    started with `storeSignals`. The run's owner only, also for a `public` run.

    The download addresses are made when you read this and do not last: read it again to get new ones.
    The events
    file and the series file are two separate downloads; assume nothing about their addresses. What the
    files hold
    is in the \"Live execution\" guide, \"Recording the signals of an attachment\".

    Args:
        run_id (str):
        attachment_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InsufficientScopeError | LiveAttachmentSignals | ResponseError
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            attachment_id=attachment_id,
            client=client,
        )
    ).parsed

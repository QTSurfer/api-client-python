from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_source_type import DataSourceType
from ...models.execute_sweep_group_request import ExecuteSweepGroupRequest
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.plan_required_error import PlanRequiredError
from ...models.response_error import ResponseError
from ...models.sweep_group_validation import SweepGroupValidation
from ...types import Response


def _get_kwargs(
    type_: DataSourceType,
    *,
    body: ExecuteSweepGroupRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/backtest/user/{type_}/executeSweepGroup/validate".format(
            type_=quote(str(type_), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> InsufficientScopeError | PlanRequiredError | ResponseError | SweepGroupValidation | None:
    if response.status_code == 200:
        response_200 = SweepGroupValidation.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ResponseError.from_dict(response.json())

        return response_400

    if response.status_code == 402:
        response_402 = PlanRequiredError.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = InsufficientScopeError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ResponseError.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ResponseError.from_dict(response.json())

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[InsufficientScopeError | PlanRequiredError | ResponseError | SweepGroupValidation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    type_: DataSourceType,
    *,
    client: AuthenticatedClient,
    body: ExecuteSweepGroupRequest,
) -> Response[InsufficientScopeError | PlanRequiredError | ResponseError | SweepGroupValidation]:
    """Check a sweep over several datasets without running it

     Takes the body `POST /backtest/user/{type}/executeSweepGroup` takes, checks it the same way
    and says what the group would be, without starting anything: nothing is prepared or queued and
    nothing counts against your plan. A body the group would refuse is refused here with the same
    status and message, with one exception: the attaches that fall outside the data of a dataset.
    The group is refused for them, and this lists each one with its dataset and the reason, while
    the rest of the answer describes the group as if they were inside.

    A `200` does not promise the group will be accepted: capacity and the runs you already have
    running are counted only when it is submitted.

    Args:
        type_ (DataSourceType): Managed exchange data sources available for backtesting.

            * `ticker` — trades. Can be prepared, executed and swept.
            * `kline` — aggregated bars (candlesticks). Can be prepared, executed and swept. A run
            reads
              bars of the `cadence` the data was prepared at: you choose the bar width when you
            prepare,
              and the strategy does not fix it. See `PrepareRequest.cadence` for the accepted values.
            * `funding` — funding rates. Can be **prepared but not executed or swept yet**: a
            `funding`
              request to `execute` or `executeSweep` is rejected with `400` before anything is queued,
              and the message names the sources that can be run.
             Example: ticker.
        body (ExecuteSweepGroupRequest): A sweep over several of your datasets. It takes the
            fields of a sweep that apply to every
            dataset (`strategyId`, `sweep`, `baseConfig`, `equityCurve`, `minTradeFloor`, `shards`,
            `offset` or `offsets`, `attachDelay`), and names the datasets in exactly one of two ways:
            `collectionId`,
            optionally with `excludeDatasetIds`, or `datasetIds`. Sending both `collectionId` and
            `datasetIds`, or neither, is `400`, and so is `excludeDatasetIds` without `collectionId`.

            `walkForward` and `attachContext` are not accepted by a group yet and are `400`. There is
            no range: each dataset runs over the whole span of its current version,
            which your plan's `maxRangeDays` must cover.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InsufficientScopeError | PlanRequiredError | ResponseError | SweepGroupValidation]
    """

    kwargs = _get_kwargs(
        type_=type_,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    type_: DataSourceType,
    *,
    client: AuthenticatedClient,
    body: ExecuteSweepGroupRequest,
) -> InsufficientScopeError | PlanRequiredError | ResponseError | SweepGroupValidation | None:
    """Check a sweep over several datasets without running it

     Takes the body `POST /backtest/user/{type}/executeSweepGroup` takes, checks it the same way
    and says what the group would be, without starting anything: nothing is prepared or queued and
    nothing counts against your plan. A body the group would refuse is refused here with the same
    status and message, with one exception: the attaches that fall outside the data of a dataset.
    The group is refused for them, and this lists each one with its dataset and the reason, while
    the rest of the answer describes the group as if they were inside.

    A `200` does not promise the group will be accepted: capacity and the runs you already have
    running are counted only when it is submitted.

    Args:
        type_ (DataSourceType): Managed exchange data sources available for backtesting.

            * `ticker` — trades. Can be prepared, executed and swept.
            * `kline` — aggregated bars (candlesticks). Can be prepared, executed and swept. A run
            reads
              bars of the `cadence` the data was prepared at: you choose the bar width when you
            prepare,
              and the strategy does not fix it. See `PrepareRequest.cadence` for the accepted values.
            * `funding` — funding rates. Can be **prepared but not executed or swept yet**: a
            `funding`
              request to `execute` or `executeSweep` is rejected with `400` before anything is queued,
              and the message names the sources that can be run.
             Example: ticker.
        body (ExecuteSweepGroupRequest): A sweep over several of your datasets. It takes the
            fields of a sweep that apply to every
            dataset (`strategyId`, `sweep`, `baseConfig`, `equityCurve`, `minTradeFloor`, `shards`,
            `offset` or `offsets`, `attachDelay`), and names the datasets in exactly one of two ways:
            `collectionId`,
            optionally with `excludeDatasetIds`, or `datasetIds`. Sending both `collectionId` and
            `datasetIds`, or neither, is `400`, and so is `excludeDatasetIds` without `collectionId`.

            `walkForward` and `attachContext` are not accepted by a group yet and are `400`. There is
            no range: each dataset runs over the whole span of its current version,
            which your plan's `maxRangeDays` must cover.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InsufficientScopeError | PlanRequiredError | ResponseError | SweepGroupValidation
    """

    return sync_detailed(
        type_=type_,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    type_: DataSourceType,
    *,
    client: AuthenticatedClient,
    body: ExecuteSweepGroupRequest,
) -> Response[InsufficientScopeError | PlanRequiredError | ResponseError | SweepGroupValidation]:
    """Check a sweep over several datasets without running it

     Takes the body `POST /backtest/user/{type}/executeSweepGroup` takes, checks it the same way
    and says what the group would be, without starting anything: nothing is prepared or queued and
    nothing counts against your plan. A body the group would refuse is refused here with the same
    status and message, with one exception: the attaches that fall outside the data of a dataset.
    The group is refused for them, and this lists each one with its dataset and the reason, while
    the rest of the answer describes the group as if they were inside.

    A `200` does not promise the group will be accepted: capacity and the runs you already have
    running are counted only when it is submitted.

    Args:
        type_ (DataSourceType): Managed exchange data sources available for backtesting.

            * `ticker` — trades. Can be prepared, executed and swept.
            * `kline` — aggregated bars (candlesticks). Can be prepared, executed and swept. A run
            reads
              bars of the `cadence` the data was prepared at: you choose the bar width when you
            prepare,
              and the strategy does not fix it. See `PrepareRequest.cadence` for the accepted values.
            * `funding` — funding rates. Can be **prepared but not executed or swept yet**: a
            `funding`
              request to `execute` or `executeSweep` is rejected with `400` before anything is queued,
              and the message names the sources that can be run.
             Example: ticker.
        body (ExecuteSweepGroupRequest): A sweep over several of your datasets. It takes the
            fields of a sweep that apply to every
            dataset (`strategyId`, `sweep`, `baseConfig`, `equityCurve`, `minTradeFloor`, `shards`,
            `offset` or `offsets`, `attachDelay`), and names the datasets in exactly one of two ways:
            `collectionId`,
            optionally with `excludeDatasetIds`, or `datasetIds`. Sending both `collectionId` and
            `datasetIds`, or neither, is `400`, and so is `excludeDatasetIds` without `collectionId`.

            `walkForward` and `attachContext` are not accepted by a group yet and are `400`. There is
            no range: each dataset runs over the whole span of its current version,
            which your plan's `maxRangeDays` must cover.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InsufficientScopeError | PlanRequiredError | ResponseError | SweepGroupValidation]
    """

    kwargs = _get_kwargs(
        type_=type_,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    type_: DataSourceType,
    *,
    client: AuthenticatedClient,
    body: ExecuteSweepGroupRequest,
) -> InsufficientScopeError | PlanRequiredError | ResponseError | SweepGroupValidation | None:
    """Check a sweep over several datasets without running it

     Takes the body `POST /backtest/user/{type}/executeSweepGroup` takes, checks it the same way
    and says what the group would be, without starting anything: nothing is prepared or queued and
    nothing counts against your plan. A body the group would refuse is refused here with the same
    status and message, with one exception: the attaches that fall outside the data of a dataset.
    The group is refused for them, and this lists each one with its dataset and the reason, while
    the rest of the answer describes the group as if they were inside.

    A `200` does not promise the group will be accepted: capacity and the runs you already have
    running are counted only when it is submitted.

    Args:
        type_ (DataSourceType): Managed exchange data sources available for backtesting.

            * `ticker` — trades. Can be prepared, executed and swept.
            * `kline` — aggregated bars (candlesticks). Can be prepared, executed and swept. A run
            reads
              bars of the `cadence` the data was prepared at: you choose the bar width when you
            prepare,
              and the strategy does not fix it. See `PrepareRequest.cadence` for the accepted values.
            * `funding` — funding rates. Can be **prepared but not executed or swept yet**: a
            `funding`
              request to `execute` or `executeSweep` is rejected with `400` before anything is queued,
              and the message names the sources that can be run.
             Example: ticker.
        body (ExecuteSweepGroupRequest): A sweep over several of your datasets. It takes the
            fields of a sweep that apply to every
            dataset (`strategyId`, `sweep`, `baseConfig`, `equityCurve`, `minTradeFloor`, `shards`,
            `offset` or `offsets`, `attachDelay`), and names the datasets in exactly one of two ways:
            `collectionId`,
            optionally with `excludeDatasetIds`, or `datasetIds`. Sending both `collectionId` and
            `datasetIds`, or neither, is `400`, and so is `excludeDatasetIds` without `collectionId`.

            `walkForward` and `attachContext` are not accepted by a group yet and are `400`. There is
            no range: each dataset runs over the whole span of its current version,
            which your plan's `maxRangeDays` must cover.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InsufficientScopeError | PlanRequiredError | ResponseError | SweepGroupValidation
    """

    return (
        await asyncio_detailed(
            type_=type_,
            client=client,
            body=body,
        )
    ).parsed

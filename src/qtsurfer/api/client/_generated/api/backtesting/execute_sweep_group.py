from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.data_source_type import DataSourceType
from ...models.execute_sweep_group_accepted import ExecuteSweepGroupAccepted
from ...models.execute_sweep_group_request import ExecuteSweepGroupRequest
from ...models.insufficient_scope_error import InsufficientScopeError
from ...models.plan_required_error import PlanRequiredError
from ...models.response_error import ResponseError
from ...types import Response


def _get_kwargs(
    type_: DataSourceType,
    *,
    body: ExecuteSweepGroupRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/backtest/user/{type_}/executeSweepGroup".format(
            type_=quote(str(type_), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ExecuteSweepGroupAccepted | InsufficientScopeError | PlanRequiredError | ResponseError | None:
    if response.status_code == 202:
        response_202 = ExecuteSweepGroupAccepted.from_dict(response.json())

        return response_202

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

    if response.status_code == 429:
        response_429 = ResponseError.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ExecuteSweepGroupAccepted | InsufficientScopeError | PlanRequiredError | ResponseError]:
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
) -> Response[ExecuteSweepGroupAccepted | InsufficientScopeError | PlanRequiredError | ResponseError]:
    """Sweep a strategy over several of your datasets at once

     Runs one parameter sweep over several of your own datasets and ranks every parameter vector by
    how it did across all of them, not on a single one. Each dataset gets an ordinary sweep, with
    the same grid, the same seed and the same `baseConfig`, over the whole span of its current
    version, so a vector is the same vector in every dataset and the datasets can be compared on
    it. Nothing is prepared beforehand: the submit prepares every dataset itself.

    Name the datasets in exactly one of two ways: `collectionId`, optionally with
    `excludeDatasetIds`, or `datasetIds`. The submit resolves the selection, freezes it, and
    answers with the datasets it froze: for each, the version it will read and the `requestId` and
    `sweepId` of its own sweep. The group is those datasets, whatever happens to the collection
    afterwards. Adding a dataset to a collection later does not change a group already submitted.

    A dataset that cannot be run is never skipped silently: the submit is `400` and names every
    dataset that is refused and why. A group needs at least two datasets once the exclusions are
    taken out.

    Read the group with `GET .../executeSweepGroup/{groupId}`. Its leaderboard counts, per
    vector, how many datasets the vector made a trade in (`entries`), in how many it gained
    (`wins`) and how those gains and losses add up in percent (`totalPnlPct`, `profitRatio`).
    The `rank` query parameter chooses the order. To read one dataset's own leaderboard, plateau
    scores and curves, use the `requestId` and `sweepId` of that dataset with
    `GET /backtest/user/{type}/executeSweep/{requestId}/{sweepId}`.

    `offset` and `attachDelay` apply to every dataset, each as for a sweep over that dataset
    alone. `offsets` runs the grid at several attaches on every dataset, and the leaderboard then
    scores a vector over datasets and offsets together. An attach that falls outside the data of
    any dataset is `400` and names it; `POST .../executeSweepGroup/validate` lists them all.
    `walkForward` and `attachContext` cannot be combined with a group yet and are `400`.

    The group counts as one of your running executions, however many datasets it holds.

    The `groupId` follows from what the group runs: the datasets and their versions, the
    strategy, the grid and its seed, `baseConfig`, `minTradeFloor`, the attach and the version of
    the platform's engine. The same submit again answers with the same `groupId` and
    `queued: false` and creates nothing. Naming the datasets by collection or by list, or the
    exclusions in another order, is the same group; one dataset more or fewer is another. A submit
    without a `seed` gets a new one each time, so it is a new group each time: send the `seed` you
    got back to repeat it.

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
        Response[ExecuteSweepGroupAccepted | InsufficientScopeError | PlanRequiredError | ResponseError]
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
) -> ExecuteSweepGroupAccepted | InsufficientScopeError | PlanRequiredError | ResponseError | None:
    """Sweep a strategy over several of your datasets at once

     Runs one parameter sweep over several of your own datasets and ranks every parameter vector by
    how it did across all of them, not on a single one. Each dataset gets an ordinary sweep, with
    the same grid, the same seed and the same `baseConfig`, over the whole span of its current
    version, so a vector is the same vector in every dataset and the datasets can be compared on
    it. Nothing is prepared beforehand: the submit prepares every dataset itself.

    Name the datasets in exactly one of two ways: `collectionId`, optionally with
    `excludeDatasetIds`, or `datasetIds`. The submit resolves the selection, freezes it, and
    answers with the datasets it froze: for each, the version it will read and the `requestId` and
    `sweepId` of its own sweep. The group is those datasets, whatever happens to the collection
    afterwards. Adding a dataset to a collection later does not change a group already submitted.

    A dataset that cannot be run is never skipped silently: the submit is `400` and names every
    dataset that is refused and why. A group needs at least two datasets once the exclusions are
    taken out.

    Read the group with `GET .../executeSweepGroup/{groupId}`. Its leaderboard counts, per
    vector, how many datasets the vector made a trade in (`entries`), in how many it gained
    (`wins`) and how those gains and losses add up in percent (`totalPnlPct`, `profitRatio`).
    The `rank` query parameter chooses the order. To read one dataset's own leaderboard, plateau
    scores and curves, use the `requestId` and `sweepId` of that dataset with
    `GET /backtest/user/{type}/executeSweep/{requestId}/{sweepId}`.

    `offset` and `attachDelay` apply to every dataset, each as for a sweep over that dataset
    alone. `offsets` runs the grid at several attaches on every dataset, and the leaderboard then
    scores a vector over datasets and offsets together. An attach that falls outside the data of
    any dataset is `400` and names it; `POST .../executeSweepGroup/validate` lists them all.
    `walkForward` and `attachContext` cannot be combined with a group yet and are `400`.

    The group counts as one of your running executions, however many datasets it holds.

    The `groupId` follows from what the group runs: the datasets and their versions, the
    strategy, the grid and its seed, `baseConfig`, `minTradeFloor`, the attach and the version of
    the platform's engine. The same submit again answers with the same `groupId` and
    `queued: false` and creates nothing. Naming the datasets by collection or by list, or the
    exclusions in another order, is the same group; one dataset more or fewer is another. A submit
    without a `seed` gets a new one each time, so it is a new group each time: send the `seed` you
    got back to repeat it.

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
        ExecuteSweepGroupAccepted | InsufficientScopeError | PlanRequiredError | ResponseError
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
) -> Response[ExecuteSweepGroupAccepted | InsufficientScopeError | PlanRequiredError | ResponseError]:
    """Sweep a strategy over several of your datasets at once

     Runs one parameter sweep over several of your own datasets and ranks every parameter vector by
    how it did across all of them, not on a single one. Each dataset gets an ordinary sweep, with
    the same grid, the same seed and the same `baseConfig`, over the whole span of its current
    version, so a vector is the same vector in every dataset and the datasets can be compared on
    it. Nothing is prepared beforehand: the submit prepares every dataset itself.

    Name the datasets in exactly one of two ways: `collectionId`, optionally with
    `excludeDatasetIds`, or `datasetIds`. The submit resolves the selection, freezes it, and
    answers with the datasets it froze: for each, the version it will read and the `requestId` and
    `sweepId` of its own sweep. The group is those datasets, whatever happens to the collection
    afterwards. Adding a dataset to a collection later does not change a group already submitted.

    A dataset that cannot be run is never skipped silently: the submit is `400` and names every
    dataset that is refused and why. A group needs at least two datasets once the exclusions are
    taken out.

    Read the group with `GET .../executeSweepGroup/{groupId}`. Its leaderboard counts, per
    vector, how many datasets the vector made a trade in (`entries`), in how many it gained
    (`wins`) and how those gains and losses add up in percent (`totalPnlPct`, `profitRatio`).
    The `rank` query parameter chooses the order. To read one dataset's own leaderboard, plateau
    scores and curves, use the `requestId` and `sweepId` of that dataset with
    `GET /backtest/user/{type}/executeSweep/{requestId}/{sweepId}`.

    `offset` and `attachDelay` apply to every dataset, each as for a sweep over that dataset
    alone. `offsets` runs the grid at several attaches on every dataset, and the leaderboard then
    scores a vector over datasets and offsets together. An attach that falls outside the data of
    any dataset is `400` and names it; `POST .../executeSweepGroup/validate` lists them all.
    `walkForward` and `attachContext` cannot be combined with a group yet and are `400`.

    The group counts as one of your running executions, however many datasets it holds.

    The `groupId` follows from what the group runs: the datasets and their versions, the
    strategy, the grid and its seed, `baseConfig`, `minTradeFloor`, the attach and the version of
    the platform's engine. The same submit again answers with the same `groupId` and
    `queued: false` and creates nothing. Naming the datasets by collection or by list, or the
    exclusions in another order, is the same group; one dataset more or fewer is another. A submit
    without a `seed` gets a new one each time, so it is a new group each time: send the `seed` you
    got back to repeat it.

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
        Response[ExecuteSweepGroupAccepted | InsufficientScopeError | PlanRequiredError | ResponseError]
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
) -> ExecuteSweepGroupAccepted | InsufficientScopeError | PlanRequiredError | ResponseError | None:
    """Sweep a strategy over several of your datasets at once

     Runs one parameter sweep over several of your own datasets and ranks every parameter vector by
    how it did across all of them, not on a single one. Each dataset gets an ordinary sweep, with
    the same grid, the same seed and the same `baseConfig`, over the whole span of its current
    version, so a vector is the same vector in every dataset and the datasets can be compared on
    it. Nothing is prepared beforehand: the submit prepares every dataset itself.

    Name the datasets in exactly one of two ways: `collectionId`, optionally with
    `excludeDatasetIds`, or `datasetIds`. The submit resolves the selection, freezes it, and
    answers with the datasets it froze: for each, the version it will read and the `requestId` and
    `sweepId` of its own sweep. The group is those datasets, whatever happens to the collection
    afterwards. Adding a dataset to a collection later does not change a group already submitted.

    A dataset that cannot be run is never skipped silently: the submit is `400` and names every
    dataset that is refused and why. A group needs at least two datasets once the exclusions are
    taken out.

    Read the group with `GET .../executeSweepGroup/{groupId}`. Its leaderboard counts, per
    vector, how many datasets the vector made a trade in (`entries`), in how many it gained
    (`wins`) and how those gains and losses add up in percent (`totalPnlPct`, `profitRatio`).
    The `rank` query parameter chooses the order. To read one dataset's own leaderboard, plateau
    scores and curves, use the `requestId` and `sweepId` of that dataset with
    `GET /backtest/user/{type}/executeSweep/{requestId}/{sweepId}`.

    `offset` and `attachDelay` apply to every dataset, each as for a sweep over that dataset
    alone. `offsets` runs the grid at several attaches on every dataset, and the leaderboard then
    scores a vector over datasets and offsets together. An attach that falls outside the data of
    any dataset is `400` and names it; `POST .../executeSweepGroup/validate` lists them all.
    `walkForward` and `attachContext` cannot be combined with a group yet and are `400`.

    The group counts as one of your running executions, however many datasets it holds.

    The `groupId` follows from what the group runs: the datasets and their versions, the
    strategy, the grid and its seed, `baseConfig`, `minTradeFloor`, the attach and the version of
    the platform's engine. The same submit again answers with the same `groupId` and
    `queued: false` and creates nothing. Naming the datasets by collection or by list, or the
    exclusions in another order, is the same group; one dataset more or fewer is another. A submit
    without a `seed` gets a new one each time, so it is a new group each time: send the `seed` you
    got back to repeat it.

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
        ExecuteSweepGroupAccepted | InsufficientScopeError | PlanRequiredError | ResponseError
    """

    return (
        await asyncio_detailed(
            type_=type_,
            client=client,
            body=body,
        )
    ).parsed

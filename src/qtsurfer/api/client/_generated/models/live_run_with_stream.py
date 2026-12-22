from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_run_desired import LiveRunDesired
from ..models.live_run_stage import LiveRunStage
from ..models.live_run_visibility import LiveRunVisibility
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_attachment import LiveAttachment
    from ..models.live_paper_config import LivePaperConfig
    from ..models.live_run_feed import LiveRunFeed
    from ..models.live_run_gate import LiveRunGate
    from ..models.live_run_params import LiveRunParams
    from ..models.live_run_stats import LiveRunStats
    from ..models.live_source import LiveSource


T = TypeVar("T", bound="LiveRunWithStream")


@_attrs_define
class LiveRunWithStream:
    """A run as `LiveRun` describes it, plus its `warmFrom` (absent only for a run started before the field existed), its
    `sandboxMinutes` (absent from a run that has no trial) and its `streamUrl` when it has one. It is what **starting a
    run** and
    `GET /strategy/{strategyId}/live` return: your own run, read with your own credentials. Stopping a run
    returns `LiveRun`, which carries none of `warmFrom`, `sandboxMinutes` or the URL, and `GET /live/{runId}` returns
    `LiveRunDetail`, which carries `warmFrom` and `sandboxMinutes` and never the URL.

        Attributes:
            strategy_id (str): Unique identifier for a compiled strategy, derived from the source itself: the same code
                always yields the same id, for every caller. How much formatting the id ignores depends on
                the language — see `POST /strategy` for exactly which rewrites preserve it and which do
                not.
                 Example: 6bsh31ikwkuivhtgcoa6s4.
            run_id (str): This run's own id — its canonical identity for `PATCH`/`PUT .../params` and for `GET
                /live/public`.
            visibility (LiveRunVisibility):
            stage (LiveRunStage): A new run starts `SANDBOX`, a trial of `sandboxMinutes` minutes at least, and never more
                than 24 hours, in which it is compared against a second execution and checked for resource use and stability. A
                run that passes moves to `LIVE` automatically when the trial is over. A run of a strategy that an earlier run of
                yours already took through the trial starts `LIVE`, unless you started it with `sandbox: true`. In upper case
                here: the `stage` of a signal (`LiveSignal`) names the same two stages in lower case, `sandbox` and `live`.
            state (str): The run's health right now: `STARTING` (the platform has not reported on it yet), `WAITING`
                (running with no market-data source attached: it holds no place on the platform until you attach one),
                `RUNNING`, `LAGGING` (behind the market data, usually while catching up; clears by itself), `HUNG` (stuck inside
                one strategy call for longer than allowed; clears when it returns), `DEGRADED` (its independent executions
                produced different signals), `FAILED` (refused, could not start or failed while running; `reason` says why) or
                `STOPPED`. `LAGGING`, `HUNG` and `DEGRADED` come and go on a running run. The set may grow: read an unknown
                value as a running run with something to look at. See the Live execution guide.
            desired (LiveRunDesired): What you last asked for. `state` can lag this briefly after `DELETE`.
            sources (list[LiveSource]): The sources the run is reading, those of its attachments that are `ATTACHING` or
                `ATTACHED`. Empty while it waits.
            params (LiveRunParams):
            params_version (int): Increments on every accepted `PUT .../params` call, including one that resends the current
                values.
            relay (bool): Whether this run's signals are relayed over the WebSocket channel described in the "Live
                execution" guide. It is the value requested at start, in either stage.
            started_at_ms (int): Epoch milliseconds.
            name (str | Unset):
            description (str | Unset):
            reason (str | Unset): Why the run stopped or failed, when there is something to say; absent otherwise. It is
                never a
                stack trace or an internal message. Either `resource: ...` (the platform stopped the run for
                exceeding its resource allowance; the text says which limit) or one of a fixed set of sentences for
                a `FAILED` run: the strategy cannot consume the source type the run was started with, the run's
                definition was refused, the pool address of a `dex` run is not a pool of its protocol on its chain,
                the platform has no room to follow the pool of a `dex` run or has no data of it, the run could not start after
                several
                attempts, the strategy failed while processing data, the run lost its data feed, or the generic
                `The run failed.`. The set may grow:
                read an unrecognised sentence as a failure and do not parse it. A `FAILED` run usually stays
                `desired: RUNNING` until you stop it, and counts as active (`409` on a new start, and toward your
                live-run limit) until then; one that cannot run, and will not by waiting, because its strategy cannot
                consume its source type or because the pool of a `dex` run is not a pool, has no room to be followed or has no
                data,
                is stopped by the platform itself (`desired: STOPPED`), so it holds no place. A `dex` pool the platform
                will not follow does not normally fail the run: its attachment ends `DETACHED` and the run waits (`WAITING`).
            attachments (list[LiveAttachment] | Unset): The market-data sources attached to the run, with their state. See
                the "Attaching and detaching a source" section of the Live execution guide.
            store_signals (bool | Unset): `true` for a run started with `storeSignals`: each of its attachments records its
                signals. Absent otherwise.
            gate (LiveRunGate | Unset): The sandbox trial's promotion verdict. Absent for the whole trial and present once
                it ends, so an absent `gate` means the trial has not finished. A run that started in `LIVE` without a trial has
                it from the start: the verdict of the earlier run it relies on, with `inheritedFrom` naming that run. `passed`
                is the verdict; the rest is diagnostic detail whose shape is not yet stabilized as public API: treat it as
                opaque.
            paper (LivePaperConfig | Unset): Paper trading for this run: the fields of a backtest's `baseConfig`, meaning
                the same, plus
                `output` and `accounts`. An empty object takes every default. A few defaults and limits are
                a paper run's own, and each field says which: the upper bound of `initialFunding`, the
                default of `percentAmountToLock`, which depends on `accounts`, and what an omitted
                `emulator` does. `emulator` takes the same object as a sweep's `baseConfig`.
                By default each quote currency the run trades gets its own simulated account, opened with
                `initialFunding` in that currency; with `accounts: instrument` each instrument gets one
                instead. Accounts are never added together. As returned on a run, the block is
                normalised: `feeRate` is resolved into `buyFeeRate`/`sellFeeRate` and defaults are filled
                in; `accounts` is returned when the request gave it.
            stats (LiveRunStats | Unset): What a run has been doing, as of its last snapshot. The platform refreshes it
                periodically
                while the run is being executed, so `opsPerSecond` is an average over that interval, not an
                instantaneous rate.
            warm_from (int | Unset): The `warmFrom` in effect for this run, in seconds: the one requested when the run was
                started or, when none was, the one the platform chose. It is never `null`. It is present on every run started
                since the field exists and absent from a run started before it existed. It never changes while the run exists.
            sandbox_minutes (int | Unset): The sandbox trial this run was given, in minutes: the one requested when the run
                was started or, when none was, the shortest one its plan gives. It is a minimum: a run that has not yet been fed
                enough of the market feed to be judged stays in the sandbox past it, up to 24 hours. It is never `null`. It is
                absent from a run that has none: one started before the field existed, and one that started in `LIVE` without a
                trial. It never changes while the run exists.
            stream_url (str | Unset): The run's secret stream URL (`wss://…`). **Treat it like a password**: anyone who
                holds it can read
                this run's signals, from the sandbox stage on. Present only when the run was started with
                `stream: true`, is wanted running, has not had its stream revoked, and your plan still lets you
                broadcast; absent otherwise (a plan that lets you broadcast again gets the same URL back). Rotate
                it with `POST /live/{runId}/stream` if it leaks, revoke it with `DELETE /live/{runId}/stream`.
            feed (LiveRunFeed | Unset): What feeds the run: the signal channel subscriptions that deliver sources to it, and
                whether
                anything does. Only `GET /live/{runId}` and `GET /strategy/{strategyId}/live` carry it; absent
                when it cannot be read at that moment, which does not change the run.
    """

    strategy_id: str
    run_id: str
    visibility: LiveRunVisibility
    stage: LiveRunStage
    state: str
    desired: LiveRunDesired
    sources: list[LiveSource]
    params: LiveRunParams
    params_version: int
    relay: bool
    started_at_ms: int
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    reason: str | Unset = UNSET
    attachments: list[LiveAttachment] | Unset = UNSET
    store_signals: bool | Unset = UNSET
    gate: LiveRunGate | Unset = UNSET
    paper: LivePaperConfig | Unset = UNSET
    stats: LiveRunStats | Unset = UNSET
    warm_from: int | Unset = UNSET
    sandbox_minutes: int | Unset = UNSET
    stream_url: str | Unset = UNSET
    feed: LiveRunFeed | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        strategy_id = self.strategy_id

        run_id = self.run_id

        visibility = self.visibility.value

        stage = self.stage.value

        state = self.state

        desired = self.desired.value

        sources = []
        for sources_item_data in self.sources:
            sources_item = sources_item_data.to_dict()
            sources.append(sources_item)

        params = self.params.to_dict()

        params_version = self.params_version

        relay = self.relay

        started_at_ms = self.started_at_ms

        name = self.name

        description = self.description

        reason = self.reason

        attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = []
            for attachments_item_data in self.attachments:
                attachments_item = attachments_item_data.to_dict()
                attachments.append(attachments_item)

        store_signals = self.store_signals

        gate: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gate, Unset):
            gate = self.gate.to_dict()

        paper: dict[str, Any] | Unset = UNSET
        if not isinstance(self.paper, Unset):
            paper = self.paper.to_dict()

        stats: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stats, Unset):
            stats = self.stats.to_dict()

        warm_from = self.warm_from

        sandbox_minutes = self.sandbox_minutes

        stream_url = self.stream_url

        feed: dict[str, Any] | Unset = UNSET
        if not isinstance(self.feed, Unset):
            feed = self.feed.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "strategyId": strategy_id,
                "runId": run_id,
                "visibility": visibility,
                "stage": stage,
                "state": state,
                "desired": desired,
                "sources": sources,
                "params": params,
                "paramsVersion": params_version,
                "relay": relay,
                "startedAtMs": started_at_ms,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if reason is not UNSET:
            field_dict["reason"] = reason
        if attachments is not UNSET:
            field_dict["attachments"] = attachments
        if store_signals is not UNSET:
            field_dict["storeSignals"] = store_signals
        if gate is not UNSET:
            field_dict["gate"] = gate
        if paper is not UNSET:
            field_dict["paper"] = paper
        if stats is not UNSET:
            field_dict["stats"] = stats
        if warm_from is not UNSET:
            field_dict["warmFrom"] = warm_from
        if sandbox_minutes is not UNSET:
            field_dict["sandboxMinutes"] = sandbox_minutes
        if stream_url is not UNSET:
            field_dict["streamUrl"] = stream_url
        if feed is not UNSET:
            field_dict["feed"] = feed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_attachment import LiveAttachment
        from ..models.live_paper_config import LivePaperConfig
        from ..models.live_run_feed import LiveRunFeed
        from ..models.live_run_gate import LiveRunGate
        from ..models.live_run_params import LiveRunParams
        from ..models.live_run_stats import LiveRunStats
        from ..models.live_source import LiveSource

        d = dict(src_dict)
        strategy_id = d.pop("strategyId")

        run_id = d.pop("runId")

        visibility = LiveRunVisibility(d.pop("visibility"))

        stage = LiveRunStage(d.pop("stage"))

        state = d.pop("state")

        desired = LiveRunDesired(d.pop("desired"))

        sources = []
        _sources = d.pop("sources")
        for sources_item_data in _sources:
            sources_item = LiveSource.from_dict(sources_item_data)

            sources.append(sources_item)

        params = LiveRunParams.from_dict(d.pop("params"))

        params_version = d.pop("paramsVersion")

        relay = d.pop("relay")

        started_at_ms = d.pop("startedAtMs")

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        reason = d.pop("reason", UNSET)

        _attachments = d.pop("attachments", UNSET)
        attachments: list[LiveAttachment] | Unset = UNSET
        if _attachments is not UNSET:
            attachments = []
            for attachments_item_data in _attachments:
                attachments_item = LiveAttachment.from_dict(attachments_item_data)

                attachments.append(attachments_item)

        store_signals = d.pop("storeSignals", UNSET)

        _gate = d.pop("gate", UNSET)
        gate: LiveRunGate | Unset
        if isinstance(_gate, Unset):
            gate = UNSET
        else:
            gate = LiveRunGate.from_dict(_gate)

        _paper = d.pop("paper", UNSET)
        paper: LivePaperConfig | Unset
        if isinstance(_paper, Unset):
            paper = UNSET
        else:
            paper = LivePaperConfig.from_dict(_paper)

        _stats = d.pop("stats", UNSET)
        stats: LiveRunStats | Unset
        if isinstance(_stats, Unset):
            stats = UNSET
        else:
            stats = LiveRunStats.from_dict(_stats)

        warm_from = d.pop("warmFrom", UNSET)

        sandbox_minutes = d.pop("sandboxMinutes", UNSET)

        stream_url = d.pop("streamUrl", UNSET)

        _feed = d.pop("feed", UNSET)
        feed: LiveRunFeed | Unset
        if isinstance(_feed, Unset):
            feed = UNSET
        else:
            feed = LiveRunFeed.from_dict(_feed)

        live_run_with_stream = cls(
            strategy_id=strategy_id,
            run_id=run_id,
            visibility=visibility,
            stage=stage,
            state=state,
            desired=desired,
            sources=sources,
            params=params,
            params_version=params_version,
            relay=relay,
            started_at_ms=started_at_ms,
            name=name,
            description=description,
            reason=reason,
            attachments=attachments,
            store_signals=store_signals,
            gate=gate,
            paper=paper,
            stats=stats,
            warm_from=warm_from,
            sandbox_minutes=sandbox_minutes,
            stream_url=stream_url,
            feed=feed,
        )

        live_run_with_stream.additional_properties = d
        return live_run_with_stream

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.execute_sweep_result_objective import ExecuteSweepResultObjective
from ..models.execute_sweep_result_order import ExecuteSweepResultOrder
from ..models.execute_sweep_result_ranking import ExecuteSweepResultRanking
from ..models.execute_sweep_result_status import ExecuteSweepResultStatus
from ..models.execute_sweep_result_view import ExecuteSweepResultView
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attach_context import AttachContext
    from ..models.execution_emulator import ExecutionEmulator
    from ..models.job_state import JobState
    from ..models.run_info import RunInfo
    from ..models.sweep_offset_attach import SweepOffsetAttach
    from ..models.sweep_progress import SweepProgress
    from ..models.sweep_run_row import SweepRunRow
    from ..models.walk_forward_result import WalkForwardResult


T = TypeVar("T", bound="ExecuteSweepResult")


@_attrs_define
class ExecuteSweepResult:
    """
    Attributes:
        sweep_id (str):
        status (ExecuteSweepResultStatus): The sweep's own status vocabulary — not the same set `state.status` below
            uses. See `state` for why.
        objective (ExecuteSweepResultObjective):
        order (ExecuteSweepResultOrder):
        progress (SweepProgress): How far along a sweep is, and — when the sweep is still running — enough to tell a
            healthy one from a stuck one. The counts partition the shards (or, for a walk-forward sweep, the folds): every
            unit is either finished, failed, waiting to be retried, or not yet started.
        leaderboard_size (int): Total result rows currently available. In the ranked `robust` view, the parameter
            vectors that have a result at any offset, not the runs.
        truncated (bool): True only when the ranked view exceeds its display limit.
        leaderboard (list[SweepRunRow]): The rows of the selected view. In the ranked `robust` view, one entry per
            parameter vector, each a `SweepRunRow` read at the vector's worst offset, with `byOffset`: vectors with a result
            at every offset first, then those still missing one (`complete: false`), then those with an aborted run at any
            offset, each group ordered by `ranking`. With `order=natural`, one row per run.
        state (JobState): Information about a single job
        emulator (ExecutionEmulator | Unset): How the orders of a backtest are filled. Omit it to keep the default
            execution: a fill at
            the signal price with the fee rates of `baseConfig`. Accepted by `execute`, by `executeSweep`
            (walk-forward included) and by the `paper` block of a live run.

            - `classic`: the default execution with a choice of fee model and slippage.
            - `amm`: orders are priced against a DEX pool, so their size moves the price they get. The
              pool's own fees apply and are charged in the quote asset: leave `feeRate`, `buyFeeRate`,
              `sellFeeRate` and `feeLeg` out (a rate other than the default, or `feeLeg: BASE`, is `400`;
              the default values are accepted and have no effect).
            - `auto`: picks one from the kind of venue. `venue: cex` is `classic`; `venue: dex` with a
              `protocol` is `amm` for that pool, and the rules of `amm` apply.

            An unknown kind, an unknown parameter or a value out of range is `400` naming it, before
            anything runs. Amounts in `amm` parameters are in the quote asset (SOL) and whole tokens.
            See the sweep guide for every parameter and its default.
        offset (str | Unset): The `offset` the sweep attached at, in one spelling (`1h30m` for `90m`, a date-time in
            UTC). Present only for a sweep with a late attach, once its data has been read. For a sweep submitted with
            `offsets`, present only with `view: offset`, as the offset asked for.
        attach_delay (str | Unset): The `attachDelay` the sweep attached at, present with `offset`; for a sweep
            submitted with `offsets`, with `offsets`.
        attach_context (AttachContext | Unset): Text the strategy reads in `onAttach`, as it reads the `data` of a
            notice in a live run: a
            flat map of text to text. In a backtest or a sweep the strategy gets it from the request,
            through the same accessors as live: `getData`, `hasData`, `getDataCount` and `getDataKey`
            of the `StrategyContext` it is given in Java, and `$context` in QTScript. Without it they
            answer `""`, `false` and `0`, as they did before this field existed.

            Up to 32 entries. Each key is lower case, starts with a letter and is made of letters,
            digits and `_`, with parts separated by `.` (`risk.score`), up to 64 characters. Each value
            is a string of 1 to 256 characters with no control characters, so a number is sent as text
            (`"72"`), and what it means is for the strategy to parse. Anything else is `400`, and the
            message says which limit it broke. They are the limits of a notice's `data`.

            `{}` and `null` are the same as leaving the field out: no change to the job or sweep, and
            nothing echoed. The other fields of the strategy's context (`getId`, `getExchange`,
            `getSegment`, the instrument) are what a backtest gives it today; this field adds to them
            and replaces none.
        run_info (RunInfo | Unset): What produced a result: the versions that computed it, the execution it traded on,
            the
            funding and fees it used and a fingerprint of its configuration. It is the same block in
            the result of `execute`, in every view of the result of `executeSweep` and in the result
            of `executeSweepGroup`.

            A field that does not apply is left out; none is ever `null`. A result computed before the
            block existed does not carry it at all, and neither does the result of a run that failed
            before it had read its configuration.

            The block describes the result it is in, so it does not change when the run is read again.
            Only the `engineVersions` and `emulator` of a sweep or of a sweep group can differ between
            two reads, while it runs.
        attached_at (int | Unset): The instant the late attach resolved to, epoch milliseconds: the first data point the
            strategy saw is the first at or after it. Present with `offset`.
        view (ExecuteSweepResultView | Unset): Present only for a sweep submitted with `offsets`. `offset` when
            `?offset=` selected one offset: the sweep as that offset alone would read. `robust` otherwise: the ranked view
            has one entry per parameter vector, read at its worst offset, with `byOffset`.
        offsets (list[str] | Unset): The offsets the sweep attaches at, sorted by what they resolve to, one spelling
            each (`1h30m` for `90m`, a date-time in UTC). Present only for a sweep submitted with `offsets`.
        grid_size (int | Unset): The parameter vectors the grid expands to; every offset runs all of them, so a sweep
            makes `gridSize` times the number of `offsets` runs. Present only for a sweep submitted with `offsets`.
        attaches (list[SweepOffsetAttach] | Unset): One element per offset, in the order of `offsets`: where it attached
            and its own `pbo`. Present only for a sweep submitted with `offsets`.
        ranking (ExecuteSweepResultRanking | Unset): Which ordering was actually applied, which is not always the one
            requested: a sweep with no stored parameter grid cannot be plateau-ranked and falls back to `raw`. Always `raw`
            when `order=natural`.
        pbo (float | Unset): Probability of backtest overfitting for the sweep as a whole, by combinatorially symmetric
            cross-validation: how often the configuration that won in-sample lands below median out-of-sample. Above ~0.5
            the sweep is selecting noise, whatever its top row says. Computed once when the last shard finishes, so it is
            absent while the sweep is still running and on sweeps too small for the statistic to mean anything.
            For a sweep submitted with `offsets` it is worked out over the runs of each offset on its own (see `attaches`).
            With `view: robust` it is the highest of them, the one of the most overfit offset, and with `view: offset` it is
            that offset's.
        pbo_splits (int | Unset): How many train/test splits the `pbo` figure was averaged over; with `offsets`, the
            splits of the offset `pbo` comes from.
        fail_reason (str | Unset): Why the sweep produced less than it should have — the cause reported by the **first**
            shard to fail, not a list. It is what turns an inscrutable empty leaderboard into an answer: a sweep can come
            back `PARTIAL` with `done: 0` because the strategy could not be loaded at all, and without this the response
            says only that nothing finished.
            First failure wins and later ones are not recorded, so on a sweep where several shards failed for different
            reasons this names one of them rather than all. Absent when no shard reported a cause, which is the normal case
            for a healthy sweep — read it together with `progress.failedShards` rather than as a count of anything. Example:
            Failed to load/configure strategy.
        walk_forward (WalkForwardResult | Unset): Present only on a sweep submitted with `walkForward`, and present from
            acceptance onward — its presence, not its contents, is what identifies a walk-forward sweep. `completedFolds` is
            0 while the first fold is still running.
    """

    sweep_id: str
    status: ExecuteSweepResultStatus
    objective: ExecuteSweepResultObjective
    order: ExecuteSweepResultOrder
    progress: SweepProgress
    leaderboard_size: int
    truncated: bool
    leaderboard: list[SweepRunRow]
    state: JobState
    emulator: ExecutionEmulator | Unset = UNSET
    offset: str | Unset = UNSET
    attach_delay: str | Unset = UNSET
    attach_context: AttachContext | Unset = UNSET
    run_info: RunInfo | Unset = UNSET
    attached_at: int | Unset = UNSET
    view: ExecuteSweepResultView | Unset = UNSET
    offsets: list[str] | Unset = UNSET
    grid_size: int | Unset = UNSET
    attaches: list[SweepOffsetAttach] | Unset = UNSET
    ranking: ExecuteSweepResultRanking | Unset = UNSET
    pbo: float | Unset = UNSET
    pbo_splits: int | Unset = UNSET
    fail_reason: str | Unset = UNSET
    walk_forward: WalkForwardResult | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sweep_id = self.sweep_id

        status = self.status.value

        objective = self.objective.value

        order = self.order.value

        progress = self.progress.to_dict()

        leaderboard_size = self.leaderboard_size

        truncated = self.truncated

        leaderboard = []
        for leaderboard_item_data in self.leaderboard:
            leaderboard_item = leaderboard_item_data.to_dict()
            leaderboard.append(leaderboard_item)

        state = self.state.to_dict()

        emulator: dict[str, Any] | Unset = UNSET
        if not isinstance(self.emulator, Unset):
            emulator = self.emulator.to_dict()

        offset = self.offset

        attach_delay = self.attach_delay

        attach_context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attach_context, Unset):
            attach_context = self.attach_context.to_dict()

        run_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.run_info, Unset):
            run_info = self.run_info.to_dict()

        attached_at = self.attached_at

        view: str | Unset = UNSET
        if not isinstance(self.view, Unset):
            view = self.view.value

        offsets: list[str] | Unset = UNSET
        if not isinstance(self.offsets, Unset):
            offsets = self.offsets

        grid_size = self.grid_size

        attaches: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attaches, Unset):
            attaches = []
            for attaches_item_data in self.attaches:
                attaches_item = attaches_item_data.to_dict()
                attaches.append(attaches_item)

        ranking: str | Unset = UNSET
        if not isinstance(self.ranking, Unset):
            ranking = self.ranking.value

        pbo = self.pbo

        pbo_splits = self.pbo_splits

        fail_reason = self.fail_reason

        walk_forward: dict[str, Any] | Unset = UNSET
        if not isinstance(self.walk_forward, Unset):
            walk_forward = self.walk_forward.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sweepId": sweep_id,
                "status": status,
                "objective": objective,
                "order": order,
                "progress": progress,
                "leaderboardSize": leaderboard_size,
                "truncated": truncated,
                "leaderboard": leaderboard,
                "state": state,
            }
        )
        if emulator is not UNSET:
            field_dict["emulator"] = emulator
        if offset is not UNSET:
            field_dict["offset"] = offset
        if attach_delay is not UNSET:
            field_dict["attachDelay"] = attach_delay
        if attach_context is not UNSET:
            field_dict["attachContext"] = attach_context
        if run_info is not UNSET:
            field_dict["runInfo"] = run_info
        if attached_at is not UNSET:
            field_dict["attachedAt"] = attached_at
        if view is not UNSET:
            field_dict["view"] = view
        if offsets is not UNSET:
            field_dict["offsets"] = offsets
        if grid_size is not UNSET:
            field_dict["gridSize"] = grid_size
        if attaches is not UNSET:
            field_dict["attaches"] = attaches
        if ranking is not UNSET:
            field_dict["ranking"] = ranking
        if pbo is not UNSET:
            field_dict["pbo"] = pbo
        if pbo_splits is not UNSET:
            field_dict["pboSplits"] = pbo_splits
        if fail_reason is not UNSET:
            field_dict["failReason"] = fail_reason
        if walk_forward is not UNSET:
            field_dict["walkForward"] = walk_forward

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attach_context import AttachContext
        from ..models.execution_emulator import ExecutionEmulator
        from ..models.job_state import JobState
        from ..models.run_info import RunInfo
        from ..models.sweep_offset_attach import SweepOffsetAttach
        from ..models.sweep_progress import SweepProgress
        from ..models.sweep_run_row import SweepRunRow
        from ..models.walk_forward_result import WalkForwardResult

        d = dict(src_dict)
        sweep_id = d.pop("sweepId")

        status = ExecuteSweepResultStatus(d.pop("status"))

        objective = ExecuteSweepResultObjective(d.pop("objective"))

        order = ExecuteSweepResultOrder(d.pop("order"))

        progress = SweepProgress.from_dict(d.pop("progress"))

        leaderboard_size = d.pop("leaderboardSize")

        truncated = d.pop("truncated")

        leaderboard = []
        _leaderboard = d.pop("leaderboard")
        for leaderboard_item_data in _leaderboard:
            leaderboard_item = SweepRunRow.from_dict(leaderboard_item_data)

            leaderboard.append(leaderboard_item)

        state = JobState.from_dict(d.pop("state"))

        _emulator = d.pop("emulator", UNSET)
        emulator: ExecutionEmulator | Unset
        if isinstance(_emulator, Unset):
            emulator = UNSET
        else:
            emulator = ExecutionEmulator.from_dict(_emulator)

        offset = d.pop("offset", UNSET)

        attach_delay = d.pop("attachDelay", UNSET)

        _attach_context = d.pop("attachContext", UNSET)
        attach_context: AttachContext | Unset
        if isinstance(_attach_context, Unset):
            attach_context = UNSET
        else:
            attach_context = AttachContext.from_dict(_attach_context)

        _run_info = d.pop("runInfo", UNSET)
        run_info: RunInfo | Unset
        if isinstance(_run_info, Unset):
            run_info = UNSET
        else:
            run_info = RunInfo.from_dict(_run_info)

        attached_at = d.pop("attachedAt", UNSET)

        _view = d.pop("view", UNSET)
        view: ExecuteSweepResultView | Unset
        if isinstance(_view, Unset):
            view = UNSET
        else:
            view = ExecuteSweepResultView(_view)

        offsets = cast(list[str], d.pop("offsets", UNSET))

        grid_size = d.pop("gridSize", UNSET)

        _attaches = d.pop("attaches", UNSET)
        attaches: list[SweepOffsetAttach] | Unset = UNSET
        if _attaches is not UNSET:
            attaches = []
            for attaches_item_data in _attaches:
                attaches_item = SweepOffsetAttach.from_dict(attaches_item_data)

                attaches.append(attaches_item)

        _ranking = d.pop("ranking", UNSET)
        ranking: ExecuteSweepResultRanking | Unset
        if isinstance(_ranking, Unset):
            ranking = UNSET
        else:
            ranking = ExecuteSweepResultRanking(_ranking)

        pbo = d.pop("pbo", UNSET)

        pbo_splits = d.pop("pboSplits", UNSET)

        fail_reason = d.pop("failReason", UNSET)

        _walk_forward = d.pop("walkForward", UNSET)
        walk_forward: WalkForwardResult | Unset
        if isinstance(_walk_forward, Unset):
            walk_forward = UNSET
        else:
            walk_forward = WalkForwardResult.from_dict(_walk_forward)

        execute_sweep_result = cls(
            sweep_id=sweep_id,
            status=status,
            objective=objective,
            order=order,
            progress=progress,
            leaderboard_size=leaderboard_size,
            truncated=truncated,
            leaderboard=leaderboard,
            state=state,
            emulator=emulator,
            offset=offset,
            attach_delay=attach_delay,
            attach_context=attach_context,
            run_info=run_info,
            attached_at=attached_at,
            view=view,
            offsets=offsets,
            grid_size=grid_size,
            attaches=attaches,
            ranking=ranking,
            pbo=pbo,
            pbo_splits=pbo_splits,
            fail_reason=fail_reason,
            walk_forward=walk_forward,
        )

        execute_sweep_result.additional_properties = d
        return execute_sweep_result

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

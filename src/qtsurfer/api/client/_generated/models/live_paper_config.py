from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.live_paper_config_accounts import LivePaperConfigAccounts
from ..models.live_paper_config_fee_leg import LivePaperConfigFeeLeg
from ..models.live_paper_config_output import LivePaperConfigOutput
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_emulator import ExecutionEmulator
    from ..models.funding_by_currency import FundingByCurrency


T = TypeVar("T", bound="LivePaperConfig")


@_attrs_define
class LivePaperConfig:
    """Paper trading for this run: the fields of a backtest's `baseConfig`, meaning the same, plus
    `output` and `accounts`. An empty object takes every default. A few defaults and limits are
    a paper run's own, and each field says which: the upper bound of `initialFunding`, the
    default of `entryPct`, which depends on `accounts`, and what an omitted
    `emulator` does. `emulator` takes the same object as a sweep's `baseConfig`.
    By default each quote currency the run trades gets its own simulated account, opened with
    `initialFunding` in that currency; with `accounts: instrument` each instrument gets one
    instead. Accounts are never added together. As returned on a run, the block is
    normalised: `feeRate` is resolved into `buyFeeRate`/`sellFeeRate` and defaults are filled
    in; `accounts` is returned when the request gave it.

        Attributes:
            initial_funding (float | FundingByCurrency | Unset): Starting capital of each account, in that account's own
                quote currency. With `accounts:
                instrument` it is the capital of EACH instrument's account: it is never the run's total
                capital and accounts are never added together.

                A number, or an amount per quote currency: each account takes the amount of its own. Every
                instrument a source of a centralised exchange names must have one, at the start and at an
                attach, or it is a `400`, and so is such a source with `*`, which names none. The quote currency of a pool is
                known only when the pool answers:
                an instrument quoted in one with no amount is left out of the paper simulation, the others
                go on, and `GET /live/{runId}/paper` lists it in `unfunded`. As returned on a run, it has
                the form it was given in.
                 Default: 100.0.
            fee_rate (float | Unset): Fee rate for both sides (0.001 = 0.1%). Accepted on start; returned resolved into the
                two fields below. Default: 0.001.
            buy_fee_rate (float | Unset): Buy-side fee rate; overrides `feeRate`.
            sell_fee_rate (float | Unset): Sell-side fee rate; overrides `feeRate`.
            fee_leg (LivePaperConfigFeeLeg | Unset): Which asset fees are charged in. Case-insensitive on start. Default:
                LivePaperConfigFeeLeg.RECEIVED.
            entry_pct (float | Unset): Share of the account's funds each entry locks, in percent, never more than the
                balance that is free. Unlike in a backtest, it wins over a `lockPcnt` given in the strategy's `params`. Omitted,
                the strategy's own setting applies, and without one 10% (the whole free balance, as a backtest, with `accounts:
                instrument`, where nothing is shared).
            percent_amount_to_lock (float | Unset): The former name of `entryPct`, still accepted. Sending both is a `400`.
            output (LivePaperConfigOutput | Unset): `separate` keeps paper output out of the run's signals (read it with
                `GET /live/{runId}/paper`); `mix` also interleaves it into the run's signals as `type: paper`, right after the
                signal that caused it. Default: LivePaperConfigOutput.SEPARATE.
            accounts (LivePaperConfigAccounts | Unset): How the run's accounts are split, fixed when it starts. `currency`
                (the default) is one shared account per quote currency: every instrument of a currency draws on the same
                balance, as on a venue with one wallet per asset. `instrument` is one isolated account per instrument, each a
                simulation of that instrument alone with its own `initialFunding`, which is what makes it comparable with a
                backtest of the instrument but less realistic, since a venue has one wallet per asset and not one per pair. It
                needs the instruments of the run named: a wildcard is refused, on every plan, at start and in every source
                attached afterwards. Default: LivePaperConfigAccounts.CURRENCY.
            emulator (ExecutionEmulator | Unset): How the orders of a backtest are filled. Omit it to keep the default
                execution: a fill at
                the signal price with the fee rates of `baseConfig`. Accepted by `execute`, by `executeSweep`
                (walk-forward included) and by the `paper` block of a live run.

                - `classic`: the default execution with a choice of fee model and slippage.
                - `amm`: orders are priced against a DEX pool, so their size moves the price they get. The
                  pool's own fees apply and are charged in the quote asset: leave `feeRate`, `buyFeeRate`,
                  `sellFeeRate` and `feeLeg` out (`feeRate` at its default and `feeLeg` as `RECEIVED` or
                  `QUOTE` are accepted and have no effect; any `buyFeeRate` or `sellFeeRate`, any other
                  `feeRate` and `feeLeg: BASE` are `400`).
                - `auto`: picks one from the kind of venue. `venue: cex` is `classic`; `venue: dex` with a
                  `protocol` is `amm` for that pool, and the rules of `amm` apply.

                An unknown kind, an unknown parameter or a value out of range is `400` naming it, before
                anything runs. Amounts in `amm` parameters are in the quote asset (SOL) and whole tokens.
                See the sweep guide for every parameter and its default.
    """

    initial_funding: float | FundingByCurrency | Unset = 100.0
    fee_rate: float | Unset = 0.001
    buy_fee_rate: float | Unset = UNSET
    sell_fee_rate: float | Unset = UNSET
    fee_leg: LivePaperConfigFeeLeg | Unset = LivePaperConfigFeeLeg.RECEIVED
    entry_pct: float | Unset = UNSET
    percent_amount_to_lock: float | Unset = UNSET
    output: LivePaperConfigOutput | Unset = LivePaperConfigOutput.SEPARATE
    accounts: LivePaperConfigAccounts | Unset = LivePaperConfigAccounts.CURRENCY
    emulator: ExecutionEmulator | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.funding_by_currency import FundingByCurrency

        initial_funding: dict[str, Any] | float | Unset
        if isinstance(self.initial_funding, Unset):
            initial_funding = UNSET
        elif isinstance(self.initial_funding, FundingByCurrency):
            initial_funding = self.initial_funding.to_dict()
        else:
            initial_funding = self.initial_funding

        fee_rate = self.fee_rate

        buy_fee_rate = self.buy_fee_rate

        sell_fee_rate = self.sell_fee_rate

        fee_leg: str | Unset = UNSET
        if not isinstance(self.fee_leg, Unset):
            fee_leg = self.fee_leg.value

        entry_pct = self.entry_pct

        percent_amount_to_lock = self.percent_amount_to_lock

        output: str | Unset = UNSET
        if not isinstance(self.output, Unset):
            output = self.output.value

        accounts: str | Unset = UNSET
        if not isinstance(self.accounts, Unset):
            accounts = self.accounts.value

        emulator: dict[str, Any] | Unset = UNSET
        if not isinstance(self.emulator, Unset):
            emulator = self.emulator.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if initial_funding is not UNSET:
            field_dict["initialFunding"] = initial_funding
        if fee_rate is not UNSET:
            field_dict["feeRate"] = fee_rate
        if buy_fee_rate is not UNSET:
            field_dict["buyFeeRate"] = buy_fee_rate
        if sell_fee_rate is not UNSET:
            field_dict["sellFeeRate"] = sell_fee_rate
        if fee_leg is not UNSET:
            field_dict["feeLeg"] = fee_leg
        if entry_pct is not UNSET:
            field_dict["entryPct"] = entry_pct
        if percent_amount_to_lock is not UNSET:
            field_dict["percentAmountToLock"] = percent_amount_to_lock
        if output is not UNSET:
            field_dict["output"] = output
        if accounts is not UNSET:
            field_dict["accounts"] = accounts
        if emulator is not UNSET:
            field_dict["emulator"] = emulator

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_emulator import ExecutionEmulator
        from ..models.funding_by_currency import FundingByCurrency

        d = dict(src_dict)

        def _parse_initial_funding(data: object) -> float | FundingByCurrency | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                initial_funding_type_1 = FundingByCurrency.from_dict(data)

                return initial_funding_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(float | FundingByCurrency | Unset, data)

        initial_funding = _parse_initial_funding(d.pop("initialFunding", UNSET))

        fee_rate = d.pop("feeRate", UNSET)

        buy_fee_rate = d.pop("buyFeeRate", UNSET)

        sell_fee_rate = d.pop("sellFeeRate", UNSET)

        _fee_leg = d.pop("feeLeg", UNSET)
        fee_leg: LivePaperConfigFeeLeg | Unset
        if isinstance(_fee_leg, Unset):
            fee_leg = UNSET
        else:
            fee_leg = LivePaperConfigFeeLeg(_fee_leg)

        entry_pct = d.pop("entryPct", UNSET)

        percent_amount_to_lock = d.pop("percentAmountToLock", UNSET)

        _output = d.pop("output", UNSET)
        output: LivePaperConfigOutput | Unset
        if isinstance(_output, Unset):
            output = UNSET
        else:
            output = LivePaperConfigOutput(_output)

        _accounts = d.pop("accounts", UNSET)
        accounts: LivePaperConfigAccounts | Unset
        if isinstance(_accounts, Unset):
            accounts = UNSET
        else:
            accounts = LivePaperConfigAccounts(_accounts)

        _emulator = d.pop("emulator", UNSET)
        emulator: ExecutionEmulator | Unset
        if isinstance(_emulator, Unset):
            emulator = UNSET
        else:
            emulator = ExecutionEmulator.from_dict(_emulator)

        live_paper_config = cls(
            initial_funding=initial_funding,
            fee_rate=fee_rate,
            buy_fee_rate=buy_fee_rate,
            sell_fee_rate=sell_fee_rate,
            fee_leg=fee_leg,
            entry_pct=entry_pct,
            percent_amount_to_lock=percent_amount_to_lock,
            output=output,
            accounts=accounts,
            emulator=emulator,
        )

        return live_paper_config

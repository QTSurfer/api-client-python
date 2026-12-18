"""Endpoints for the ``Live Execution`` tag — re-exported from the generated tree.

Use ``get_live_run_signals`` to read recorded signals after a disconnect or
when a run did not request WebSocket relay. A ``410`` response means its cursor
expired; restart from the error's ``availableSinceMs`` value. Paper endpoints
read simulated account state and equity history; ``send_live_command`` delivers
a transient command to a running strategy over REST. ``get_live_run`` reads a
specific run, while ``rotate_live_stream`` and ``revoke_live_stream`` manage a
stream URL issued when starting a run with ``stream=True``.
``attach_live_source`` and ``detach_live_source`` change a run's market-data sources without
stopping it. The run lists expose received deliveries, current or past instruments, and closed
paper trades. For conditional reads, pass an ETag as ``if_none_match`` to
``get_live_run.sync_detailed`` and inspect the response status and headers.
"""

from qtsurfer.api.client._generated.api.live_execution import (
    attach_live_source,
    delete_live_attachment_signals,
    detach_live_source,
    get_live,
    get_live_attachment_signals,
    get_live_paper_accounts,
    get_live_paper_curves_across_runs,
    get_live_paper_runs_summary,
    get_live_run,
    get_live_run_paper,
    get_live_run_paper_equity,
    get_live_run_paper_instruments,
    get_live_run_paper_pnl,
    get_live_run_paper_summary,
    get_live_run_signals,
    list_live,
    list_live_run_deliveries,
    list_live_run_instruments,
    list_live_run_trades,
    list_public_live,
    mint_live_connection_token,
    revoke_live_stream,
    rotate_live_stream,
    send_live_command,
    start_live,
    stop_live,
    update_live,
    update_live_params,
)

__all__ = [
    "attach_live_source",
    "detach_live_source",
    "get_live",
    "get_live_run",
    "get_live_run_paper",
    "get_live_run_paper_equity",
    "get_live_run_signals",
    "get_live_run_paper_summary",
    "get_live_run_paper_pnl",
    "get_live_run_paper_instruments",
    "get_live_paper_runs_summary",
    "get_live_paper_curves_across_runs",
    "get_live_paper_accounts",
    "get_live_attachment_signals",
    "delete_live_attachment_signals",
    "list_live",
    "list_live_run_trades",
    "list_live_run_instruments",
    "list_live_run_deliveries",
    "list_public_live",
    "mint_live_connection_token",
    "revoke_live_stream",
    "rotate_live_stream",
    "start_live",
    "send_live_command",
    "stop_live",
    "update_live",
    "update_live_params",
]

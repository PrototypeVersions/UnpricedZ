"""Reconcile expired Risk Lab issue windows using the exchange calendar."""

import pandas as pd

from risk_lab.storage import ROOT, config, write
from unpriced.data import exchange_schedule


def record_expired_windows(directory, checked_at):
    checked_at = pd.Timestamp(checked_at)
    if checked_at.tzinfo is None:
        raise ValueError("The review timestamp must include a timezone")

    forecast_dates = {path.stem for path in (directory / "forecasts").glob("*.json")}
    if not forecast_dates:
        return []

    local_date = checked_at.tz_convert("America/New_York").date()
    calendar = exchange_schedule(min(forecast_dates), local_date)
    entry_opens = calendar.market_open.shift(-1)
    written = []
    for session, entry_open in entry_opens[entry_opens <= checked_at].items():
        date = session.date().isoformat()
        path = directory / "operations" / f"{date}-missed.json"
        if date in forecast_dates or path.exists():
            continue
        write(path, {"at": checked_at.isoformat(), "sessionDate": date,
                     "entryOpen": entry_open.isoformat(), "source": "exchange-calendar reconciliation",
                     "reason": "No forecast recorded by the pre-entry deadline"}, immutable=True)
        written.append(date)
    return written


if __name__ == "__main__":
    directory = ROOT / "risk_records" / config()["experiment"]
    written = record_expired_windows(directory, pd.Timestamp.now(tz="UTC"))
    print("Expired Risk Lab windows recorded:", ", ".join(written) or "none")

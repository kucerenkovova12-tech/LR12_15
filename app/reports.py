from datetime import datetime, timedelta, timezone
from pathlib import Path

from sqlalchemy import text
from sqlalchemy.orm import Session

REPORT_DAYS = 30
_TOP_SQL = text((Path(__file__).with_name("reports.sql")).read_text(encoding="utf-8"))


def top_products(session: Session, days: int = REPORT_DAYS) -> list[dict]:
    since = datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(days=days)
    rows = session.execute(_TOP_SQL, {"since": since}).mappings()
    return [dict(row) for row in rows]

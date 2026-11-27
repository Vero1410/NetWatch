import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlparse

DB_PATH = Path(__file__).resolve().parent / "netwatch.db"


def connect():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS targets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                target_type TEXT NOT NULL CHECK(target_type IN ('website','host')),
                address TEXT NOT NULL,
                timeout INTEGER NOT NULL DEFAULT 5,
                created_at TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS checks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                target_id INTEGER NOT NULL,
                is_up INTEGER NOT NULL,
                latency_ms REAL,
                message TEXT,
                checked_at TEXT NOT NULL,
                FOREIGN KEY(target_id) REFERENCES targets(id) ON DELETE CASCADE
            )
        """)
        conn.execute("PRAGMA foreign_keys = ON")


def validate_target(name, target_type, address):
    name, address = name.strip(), address.strip()
    if not name:
        raise ValueError("Enter a display name.")
    if not address:
        raise ValueError("Enter an address.")
    if target_type == "website":
        candidate = address if "://" in address else "https://" + address
        parsed = urlparse(candidate)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            raise ValueError("Enter a valid website domain or URL.")
    elif any(ch.isspace() for ch in address):
        raise ValueError("Host/IP address cannot contain spaces.")
    return name, address


def add_target(name, target_type, address, timeout=5):
    name, address = validate_target(name, target_type, address)
    if target_type not in ("website", "host"):
        raise ValueError("Choose website or host.")
    with connect() as conn:
        conn.execute(
            "INSERT INTO targets(name,target_type,address,timeout,created_at) VALUES(?,?,?,?,?)",
            (name, target_type, address, int(timeout), datetime.now().isoformat(timespec="seconds")),
        )


def get_targets():
    with connect() as conn:
        rows = conn.execute("SELECT * FROM targets ORDER BY id DESC").fetchall()
    return [dict(r) for r in rows]


def delete_target(target_id):
    with connect() as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("DELETE FROM checks WHERE target_id=?", (target_id,))
        conn.execute("DELETE FROM targets WHERE id=?", (target_id,))


def save_result(target_id, result):
    with connect() as conn:
        conn.execute(
            "INSERT INTO checks(target_id,is_up,latency_ms,message,checked_at) VALUES(?,?,?,?,?)",
            (target_id, int(bool(result["is_up"])), result.get("latency_ms"), result.get("message", ""),
             datetime.now().isoformat(timespec="seconds")),
        )


def get_latest_statuses():
    with connect() as conn:
        rows = conn.execute("""
            SELECT c.* FROM checks c
            INNER JOIN (SELECT target_id, MAX(id) AS latest_id FROM checks GROUP BY target_id) x
            ON c.id=x.latest_id
        """).fetchall()
    return {r["target_id"]: dict(r) for r in rows}


def get_history(hours=24):
    since = (datetime.now() - timedelta(hours=int(hours))).isoformat(timespec="seconds")
    with connect() as conn:
        rows = conn.execute("""
            SELECT c.*, t.name, t.target_type, t.address
            FROM checks c JOIN targets t ON t.id=c.target_id
            WHERE c.checked_at >= ? ORDER BY c.id DESC
        """, (since,)).fetchall()
    return [dict(r) for r in rows]


def get_summary():
    targets = get_targets()
    latest = get_latest_statuses()
    online = sum(1 for t in targets if latest.get(t["id"], {}).get("is_up") == 1)
    return {"total": len(targets), "online": online}

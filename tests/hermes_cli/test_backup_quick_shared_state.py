"""Quick-state snapshots must cover every non-regenerable root store.

``shared-state.db`` is the root store of the hosted rooms (e.g. PERMANENT
SUMMIT): losing it is irreversible for the room, so ``hermes backup --quick``,
``/snapshot`` and the update-pipeline snapshots (#15733) must capture it
WAL-safely like the other live DBs. Fork-only contract — re-land at bring
(registry 011, ``standards/patches/registry.yaml``).
"""

import sqlite3


def test_shared_state_db_in_quick_state_files():
    from hermes_cli.backup import _QUICK_STATE_FILES

    assert "shared-state.db" in _QUICK_STATE_FILES


def test_quick_snapshot_captures_shared_state_db(tmp_path):
    from hermes_cli.backup import create_quick_snapshot

    hermes_home = tmp_path / ".hermes"
    hermes_home.mkdir(parents=True)
    with sqlite3.connect(hermes_home / "shared-state.db") as conn:
        conn.execute("CREATE TABLE hosted_rooms (room_id TEXT PRIMARY KEY, name TEXT)")
        conn.execute("INSERT INTO hosted_rooms VALUES ('rm-psummit', 'PERMANENT SUMMIT')")
        conn.commit()
    conn.close()

    snap_id = create_quick_snapshot(hermes_home=hermes_home)
    copy = hermes_home / "state-snapshots" / snap_id / "shared-state.db"
    assert copy.exists(), "hosted-rooms root store must land in the quick snapshot"

    with sqlite3.connect(f"file:{copy}?mode=ro", uri=True) as conn:
        (name,) = conn.execute(
            "SELECT name FROM hosted_rooms WHERE room_id='rm-psummit'"
        ).fetchone()
    conn.close()
    assert name == "PERMANENT SUMMIT", "snapshot copy must be a readable, complete DB"

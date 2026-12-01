import json
import sqlite3

from pathlib import Path
from typing import Any


class TaskRepository:
    def __init__(
        self,
        db_path: str = "data/tasks.db"
    ):
        self.db_path = db_path

        Path(db_path).parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.init_db()

    def connect(self):
        return sqlite3.connect(self.db_path)

    def init_db(self):
        with self.connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS tasks (
                    id TEXT PRIMARY KEY,
                    question TEXT NOT NULL,
                    status TEXT NOT NULL,
                    progress INTEGER DEFAULT 0,
                    current_step TEXT,
                    result TEXT,
                    error TEXT,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    finished_at TEXT
                )
                """
            )

            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS task_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    task_id TEXT NOT NULL,
                    event_type TEXT NOT NULL,
                    payload TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY(task_id)
                        REFERENCES tasks(id)
                )
                """
            )

            conn.execute(
                """
                CREATE INDEX IF NOT EXISTS
                idx_task_events_task_id_id
                ON task_events(task_id, id)
                """
            )

    def create_task(self, task: dict):
        with self.connect() as conn:
            conn.execute("""
                INSERT INTO tasks (
                    id, question, status, progress,
                    current_step, created_at, updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                task["id"],
                task["question"],
                "pending",
                0,
                None,
                task["created_at"],
                task["created_at"],
            ))

    def update_task(self, task_id: str, **fields):
        allowed = {
            "status",
            "progress",
            "current_step",
            "result",
            "error",
            "updated_at",
            "finished_at",
        }

        if not fields or not set(fields).issubset(allowed):
            raise ValueError("Invalid fields")

        assignments = ", ".join(
            f"{key} = ?" for key in fields
        )

        values = list(fields.values())
        values.append(task_id)

        with self.connect() as conn:
            cursor = conn.execute(
                f"""
                UPDATE tasks
                SET {assignments}
                WHERE id = ?
                """,
                values
            )

            if cursor.rowcount == 0:
                raise ValueError("Task not found")

    def get_task(self, task_id: str):
        with self.connect() as conn:
            conn.row_factory = sqlite3.Row

            row = conn.execute(
                "SELECT * FROM tasks WHERE id = ?",
                (task_id,)
            ).fetchone()

            return dict(row) if row else None

    def list_tasks(self, limit: int = 20):
        with self.connect() as conn:
            conn.row_factory = sqlite3.Row

            rows = conn.execute("""
                SELECT * FROM tasks
                ORDER BY created_at DESC
                LIMIT ?
            """, (limit,)).fetchall()

            return [dict(row) for row in rows]

    def add_event(
        self,
        task_id: str,
        event_type: str,
        payload: dict[str, Any],
        created_at: str,
    ):
        with self.connect() as conn:
            cursor = conn.execute("""
                INSERT INTO task_events (
                    task_id, event_type, payload, created_at
                )
                VALUES (?, ?, ?, ?)
            """, (
                task_id,
                event_type,
                json.dumps(payload, ensure_ascii=False),
                created_at,
            ))

            return cursor.lastrowid

    def list_events(
        self,
        task_id: str,
        after_id: int = 0,
        limit: int = 100,
    ):
        with self.connect() as conn:
            conn.row_factory = sqlite3.Row

            rows = conn.execute("""
                SELECT * FROM task_events
                WHERE task_id = ? AND id > ?
                ORDER BY id ASC
                LIMIT ?
            """, (
                task_id,
                after_id,
                limit,
            )).fetchall()

            result = []

            for row in rows:
                item = dict(row)
                item["payload"] = json.loads(
                    item["payload"]
                )
                result.append(item)

            return result

    def count_tasks(self):
        with self.connect() as conn:
            return conn.execute(
                "SELECT COUNT(*) FROM tasks"
            ).fetchone()[0]

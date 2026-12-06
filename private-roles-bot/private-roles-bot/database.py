from datetime import datetime
from typing import Optional

import asyncpg

SCHEMA = """
CREATE TABLE IF NOT EXISTS subscriptions (
    user_id          BIGINT PRIMARY KEY,
    role_id          BIGINT NOT NULL,
    role_name        TEXT NOT NULL,
    voice_channel_id BIGINT,
    panel_channel_id BIGINT,
    panel_message_id BIGINT,
    started_at       TIMESTAMPTZ NOT NULL DEFAULT now(),
    expires_at       TIMESTAMPTZ NOT NULL
);
CREATE INDEX IF NOT EXISTS subscriptions_expires_idx ON subscriptions (expires_at);
ALTER TABLE subscriptions ADD COLUMN IF NOT EXISTS original_name TEXT;
ALTER TABLE subscriptions ADD COLUMN IF NOT EXISTS had_icon BOOLEAN NOT NULL DEFAULT FALSE;
"""


class Database:
    def __init__(self, dsn: str):
        self.dsn = dsn
        self.pool: Optional[asyncpg.Pool] = None

    async def connect(self) -> None:
        self.pool = await asyncpg.create_pool(self.dsn, min_size=1, max_size=5)
        await self.pool.execute(SCHEMA)

    async def close(self) -> None:
        if self.pool:
            await self.pool.close()

    async def get(self, user_id: int) -> Optional[asyncpg.Record]:
        return await self.pool.fetchrow("SELECT * FROM subscriptions WHERE user_id = $1", user_id)

    async def get_by_role(self, role_id: int) -> Optional[asyncpg.Record]:
        return await self.pool.fetchrow("SELECT * FROM subscriptions WHERE role_id = $1", role_id)

    async def all(self) -> list[asyncpg.Record]:
        return await self.pool.fetch("SELECT * FROM subscriptions ORDER BY expires_at ASC")

    async def expired(self) -> list[asyncpg.Record]:
        return await self.pool.fetch("SELECT * FROM subscriptions WHERE expires_at <= now()")

    async def create(
        self, user_id: int, role_id: int, role_name: str, expires_at: datetime,
        original_name: str, had_icon: bool,
    ) -> None:
        await self.pool.execute(
            "INSERT INTO subscriptions (user_id, role_id, role_name, expires_at, original_name, had_icon) "
            "VALUES ($1, $2, $3, $4, $5, $6)",
            user_id, role_id, role_name, expires_at, original_name, had_icon,
        )

    async def delete(self, user_id: int) -> None:
        await self.pool.execute("DELETE FROM subscriptions WHERE user_id = $1", user_id)

    async def set_expiry(self, user_id: int, expires_at: datetime) -> None:
        await self.pool.execute("UPDATE subscriptions SET expires_at = $2 WHERE user_id = $1", user_id, expires_at)

    async def set_role_name(self, user_id: int, name: str) -> None:
        await self.pool.execute("UPDATE subscriptions SET role_name = $2 WHERE user_id = $1", user_id, name)

    async def set_voice(self, user_id: int, channel_id: Optional[int]) -> None:
        await self.pool.execute("UPDATE subscriptions SET voice_channel_id = $2 WHERE user_id = $1", user_id, channel_id)

    async def set_panel(self, user_id: int, channel_id: int, message_id: int) -> None:
        await self.pool.execute(
            "UPDATE subscriptions SET panel_channel_id = $2, panel_message_id = $3 WHERE user_id = $1",
            user_id, channel_id, message_id,
        )

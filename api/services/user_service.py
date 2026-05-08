import logging
from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from data.models import User

logger = logging.getLogger(__name__)


async def create_user(obj: User, db: AsyncSession) -> Optional[int]:
    try:
        db.add(obj)
        await db.commit()
        await db.refresh(obj)
        return obj.id
    except Exception:
        logger.exception("[user : create_user]")
        await db.rollback()
        return None


async def find_by_id(id: int, db: AsyncSession) -> Optional[User]:
    try:
        stmt = select(User).where(User.id == id)
        result = await db.execute(stmt)
        return result.scalar_one_or_none()
    except Exception:
        logger.exception("[user : find by id]")
        return None


async def find_by_username(username: str, db: AsyncSession) -> Optional[User]:
    try:
        stmt = select(User).where(User.username == username)
        result = await db.execute(stmt)
        return result.scalar_one_or_none()
    except Exception:
        logger.exception("[user : find by username]")
        return None

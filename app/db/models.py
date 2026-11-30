import enum

from sqlalchemy import String, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)


class Role(enum.Enum):
    CUSTOMER = "CUSTOMER"
    ADMIN = "ADMIN"


class User(Base):
    __tablename__ = "users"
    __table_args__ = (UniqueConstraint(
        "provider",
        "provider_user_id",
        name = "uq_users_provider_user"
    ))

    email: Mapped[str | None] = mapped_column(String(255), unique=True)
    password_hash: Mapped[str | None] = mapped_column(String(255))
    role: Mapped[Role] = mapped_column(default=Role.CUSTOMER)
    provider = Mapped[str | None] = mapped_column(String(50))
    provider_user_id = Mapped[str | None] = mapped_column(String(255))
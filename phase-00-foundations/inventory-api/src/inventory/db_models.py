from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from src.inventory.database import Base


class DeviceRecord(Base):
    __tablename__ = "devices"

    hostname: Mapped[str] = mapped_column(String(255), primary_key=True)
    ip_address: Mapped[str] = mapped_column(String(45), unique=True, nullable=False)
    vendor: Mapped[str] = mapped_column(String(100), nullable=False)
    model: Mapped[str] = mapped_column(String(100), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False)

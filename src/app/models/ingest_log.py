from datetime import datetime

from sqlalchemy import DateTime, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from src.app.core.database import Base


class IngestLog(Base):
    """每次上传的入库日志，出问题时可回溯"""

    __tablename__ = "ingest_logs"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    sop_instance_uid: Mapped[str | None] = mapped_column(String(128))
    filename: Mapped[str | None] = mapped_column(String(256))
    status: Mapped[str] = mapped_column(String(32))   # success | duplicate | invalid | error
    detail: Mapped[str | None] = mapped_column(Text)  # 失败原因
    source: Mapped[str | None] = mapped_column(String(64))
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

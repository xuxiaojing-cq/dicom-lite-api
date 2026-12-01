from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Index, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.app.core.database import Base


class Study(Base):
    __tablename__ = "studies"
    __table_args__ = (
        # 按患者+检查日期检索是高频查询，建复合索引
        Index("ix_studies_patient_date", "patient_pk", "study_date"),
        Index("ix_studies_modality", "modality"),
    )

    study_instance_uid: Mapped[str] = mapped_column(String(128), primary_key=True)
    patient_pk: Mapped[int] = mapped_column(ForeignKey("patients.id"))
    study_date: Mapped[date | None] = mapped_column(Date)
    study_description: Mapped[str | None] = mapped_column(String(256))
    modality: Mapped[str | None] = mapped_column(String(32))
    source: Mapped[str | None] = mapped_column(String(64))

    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    patient: Mapped["Patient"] = relationship(back_populates="studies")  # noqa: F821
    series_list: Mapped[list["Series"]] = relationship(back_populates="study")  # noqa: F821

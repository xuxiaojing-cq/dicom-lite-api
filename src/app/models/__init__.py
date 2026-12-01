# 在 models/__init__.py 里统一导入，让 Alembic 能发现所有表
from src.app.models.ingest_log import IngestLog
from src.app.models.instance import Instance
from src.app.models.patient import Patient
from src.app.models.series import Series
from src.app.models.study import Study

__all__ = ["Patient", "Study", "Series", "Instance", "IngestLog"]

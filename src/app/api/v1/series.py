from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.app.core.database import get_db

router = APIRouter(prefix="/studies", tags=["series"])


@router.get("/{study_uid}/series")
def list_series(study_uid: str, db: Session = Depends(get_db)):
    """返回指定 Study 下的所有 Series 列表。
    TODO 第 4 周实现：
      1. 确认 study_uid 存在且未软删，不存在返回 404
      2. 查 series 表，过滤 study_instance_uid + deleted_at IS NULL
      3. 返回 {code:0, data:[...]}
    """
    raise NotImplementedError

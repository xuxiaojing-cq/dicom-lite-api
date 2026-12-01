from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.app.core.database import get_db

router = APIRouter(prefix="/instances", tags=["instances"])


@router.get("/{sop_uid}/file")
def download_instance(sop_uid: str, db: Session = Depends(get_db)):
    """下载原始 DICOM 文件，Content-Type: application/dicom。
    供 PACS 对接演示用——面试时可以演示"下载后 md5 与上传时一致"。
    TODO 第 4 周实现：
      1. 查 instance 表拿 file_path，不存在返回 404
      2. 确认文件在磁盘上存在
      3. 返回 FileResponse(file_path, media_type="application/dicom")
    """
    raise NotImplementedError

from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session

from src.app.core.database import get_db

router = APIRouter(prefix="/studies", tags=["studies"])


@router.post("/upload")
def upload_dicom(
    file: UploadFile = File(...),
    source: str = "default",
    db: Session = Depends(get_db),
):
    """上传单个 DICOM 文件，解析 tag 后写入 patient/study/series/instance 四张表。
    TODO 第 2 周实现：
      1. 校验文件大小 < settings.max_file_size_mb
      2. pydicom.dcmread() 解析，失败返回 422
      3. 按 SOPInstanceUID 判断是否重复（幂等），重复返回 409
      4. 写 patient/study/series/instance，写 ingest_log
      5. 返回 {code:0, data:{sop_instance_uid, study_instance_uid}}
    """
    raise NotImplementedError


@router.get("")
def list_studies(
    patient_id: str | None = None,
    modality: str | None = None,
    date_from: str | None = None,
    date_to: str | None = None,
    offset: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
):
    """按条件检索 Study 列表，返回 total + items。
    TODO 第 4 周实现：
      1. 拼接过滤条件（patient_id / modality / date range）
      2. count 查询拿 total
      3. offset/limit 分页拿 items
      4. 返回 {code:0, data:{total, items}}
    分页用 offset+limit（v1 数据量 <10 万）；
    若将来数据量过百万，应改为基于 study_instance_uid 的游标分页。
    """
    raise NotImplementedError


@router.get("/{study_uid}")
def get_study(study_uid: str, db: Session = Depends(get_db)):
    """返回 Study 详情，含 Patient 信息和 Series 摘要（避免前端多次请求）。
    TODO 第 4 周实现
    """
    raise NotImplementedError


@router.delete("/{study_uid}")
def delete_study(study_uid: str, db: Session = Depends(get_db)):
    """软删除：写 deleted_at，不物理删除。
    医疗场景数据不能随意删除——物理删可能影响审计和监管合规。
    TODO 第 4 周实现
    """
    raise NotImplementedError

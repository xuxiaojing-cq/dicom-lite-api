from fastapi import APIRouter

router = APIRouter()


@router.get("/healthz", tags=["health"])
async def liveness():
    """存活探针：进程活着就返回 ok，K8s liveness probe 用"""
    return {"status": "ok"}


@router.get("/readyz", tags=["health"])
async def readiness():
    """就绪探针：能处理请求才返回 ok，K8s readiness probe 用
    TODO 第 6 周补：检查数据库连接是否正常
    """
    return {"status": "ok"}

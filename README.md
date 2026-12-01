# dicom-lite-api

基于 FastAPI + PostgreSQL 的 DICOM 影像元数据检索服务。

解析 DICOM 文件的元数据（tag），按 Patient / Study / Series / Instance 四层结构入库，提供 HTTP 接口供检索与下载。不处理像素数据，只管元数据。

> 当前状态：项目骨架。健康检查可用，业务接口尚未实现（返回 501），表迁移尚未加入。

## 快速开始

```bash
# 1. 克隆并进入目录
git clone git@github.com:xuxiaojing-cq/dicom-lite-api.git
cd dicom-lite-api

# 2. 安装开发依赖
python3 -m venv .venv && source .venv/bin/activate
make install

# 3. 配置环境变量
cp .env.example .env

# 4. 启动服务（含数据库）
make up

# 5. 确认服务正常
curl http://localhost:8000/healthz
# → {"status":"ok"}
```

API 文档：启动后访问 http://localhost:8000/docs

## 架构

```
上传 DICOM 文件
      │
      ▼
POST /api/v1/studies/upload
      │
      ├─ pydicom 解析 tag
      ├─ 校验（大小 / 格式 / 重复）
      └─ 写入 patient → study → series → instance
                                              │
                              GET /api/v1/studies          ← 按条件检索
                              GET /api/v1/instances/{uid}/file  ← 下载原文件
```

## 接口列表

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/healthz` | 存活探针 |
| GET | `/readyz` | 就绪探针 |
| POST | `/api/v1/studies/upload` | 上传 DICOM 文件 |
| GET | `/api/v1/studies` | 检索 Study 列表（支持按 patient_id / modality / 日期过滤） |
| GET | `/api/v1/studies/{study_uid}` | Study 详情（含 Patient 信息和 Series 摘要） |
| GET | `/api/v1/studies/{study_uid}/series` | Series 列表 |
| GET | `/api/v1/instances/{sop_uid}/file` | 下载原始 DICOM 文件 |
| DELETE | `/api/v1/studies/{study_uid}` | 软删除 Study |

## 设计决策

见 [docs/decisions.md](docs/decisions.md)。每条记录了背景、选择、代价和何时改。

## 相关项目

- [ops-notes](https://github.com/xuxiaojing-cq/ops-notes)：运维学习笔记（Linux / 监控告警 / 容器与 K8s / AI 工程化）

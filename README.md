# dicom-lite-api

基于 FastAPI + PostgreSQL 的 DICOM 影像元数据检索服务。

解析 DICOM 文件的元数据（tag），按 Patient / Study / Series / Instance 四层结构入库，提供 HTTP 接口供检索与下载。不处理像素数据，只管元数据。

> 当前状态：项目骨架。健康检查可用，业务接口尚未实现（返回 501），表迁移尚未加入。

## 这个项目解决什么问题

医院里每做一次检查（CT、MR、超声），设备会产出一批 DICOM 文件。文件里除了图像像素，还有一份元数据：患者是谁、什么时候做的、哪台设备、属于哪个序列。**影像系统真正难的部分，往往不是看图，而是把这几层元数据理清楚、存下来、查得快。**

这个项目就是那套「存和查」的最小版本：

1. 收一个 DICOM 文件 → 解析出患者、检查、序列、实例四层信息 → 入库
2. 按患者 / 检查日期 / 设备类型检索
3. 按 UID 把原始文件取回来
4. 删除是软删除，历史留痕

对应的真实场景：院内 PACS 归档、检查数据采集、跨院调阅。它不做 AI 推理，也不做影像渲染——只做数据层那一块，但做得完整、可交付。

## 仓库约定

- `main` 始终可运行，不直接在上面写代码
- 每次改动开分支 → 提交 → 推远端 → 网页开 PR → 合并
- 设计上有取舍的地方，写进 `docs/decisions.md`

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

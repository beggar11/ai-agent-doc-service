# Findings & Decisions

## Requirements
- 构建一个 AI Agent 文档服务（知识管理平台）
- **目标用户：** 同时服务 AI Agent（知识检索）和人类开发者（文档查阅）
- **部署形态：** Web 应用（前后端分离）
- **核心功能：**
  - 文档存储与全文检索
  - 基于文档的智能问答（RAG）
  - AI Agent 自动生成/整理文档
  - 文档版本管理与变更历史
- **技术栈：** Python 后端 + OpenAI API + Vue 前端
- **文档格式：** Markdown + 纯文本（MVP）
- **用户系统：** MVP 阶段无需多用户/认证

## Architecture Design

### 整体架构
```
┌─────────────┐     HTTP/REST     ┌──────────────┐
│  Vue 前端    │ ◄──────────────► │  FastAPI 后端  │
│  (Vite SPA) │                   │  (Python)     │
└─────────────┘                   └──────┬───────┘
                                         │
                    ┌────────────────────┼────────────────────┐
                    │                    │                    │
              ┌─────▼─────┐    ┌───────▼───────┐    ┌───────▼───────┐
              │  SQLite    │    │   ChromaDB    │    │  OpenAI API   │
              │  + FTS5    │    │  (向量存储)    │    │  (LLM+Embed)  │
              └───────────┘    └───────────────┘    └───────────────┘
```

### 项目结构
```
hxtcode/
├── backend/                     # Python FastAPI 后端
│   ├── app/
│   │   ├── api/                 # API 路由 (5 modules)
│   │   ├── core/                # 配置 & 数据库
│   │   ├── models/              # ORM 模型
│   │   ├── schemas/             # Pydantic schema
│   │   ├── services/            # 业务逻辑 (5 services)
│   │   └── vector_store/        # ChromaDB 封装
│   ├── requirements.txt
│   └── .env.example
├── frontend/                    # Vue 3 + Vite 前端
│   ├── src/
│   │   ├── api/                 # Axios API 层
│   │   ├── components/          # 可复用组件 (3)
│   │   ├── views/               # 页面 (4)
│   │   ├── router/              # Vue Router
│   │   └── stores/              # Pinia stores
│   └── vite.config.js
├── task_plan.md
├── findings.md
└── progress.md
```

## API Design (10 endpoints)

| Method | Path | Description |
|--------|------|-------------|
| POST | /api/documents | 创建文档 + 自动向量索引 |
| GET | /api/documents | 获取文档列表 |
| GET | /api/documents/{id} | 获取文档详情 |
| PUT | /api/documents/{id} | 更新文档（自动创建版本） |
| DELETE | /api/documents/{id} | 删除文档及所有版本 |
| GET | /api/documents/{id}/versions | 获取版本历史列表 |
| GET | /api/documents/{id}/versions/{vid} | 获取特定版本内容 |
| POST | /api/search | 全文检索 + 向量混合搜索 |
| POST | /api/qa | RAG 智能问答 |
| POST | /api/generate | AI 文档生成 |
| GET | /api/health | 健康检查 |

## RAG 流程
```
文档入库 → 文本分块(chunking) → 生成 embedding → 存入 ChromaDB
用户提问 → query embedding → 向量检索 top-k 相关块
相关块 + 用户问题 → 拼装 prompt → 调用 OpenAI Chat → 返回答案
```

## Technical Decisions
| Decision | Rationale |
|----------|-----------|
| Python + FastAPI 后端 | 用户偏好 + AI/ML 生态最成熟 |
| OpenAI API | 用户偏好，效果好，接入简单 |
| Vue 3 + Vite 前端 | 用户偏好 |
| SQLite + FTS5 | 零配置，内置全文检索，适合 MVP |
| ChromaDB | Python 原生，零配置，轻量向量数据库 |
| 直接调用 OpenAI API | MVP 避免过度抽象（不用 LangChain/LlamaIndex） |
| Element Plus | Vue 3 最成熟的 UI 组件库 |
| 版本全量快照 | 简单可靠，MVP 阶段不引入 diff 复杂度 |
| 无用户认证 | 用户确认 MVP 暂不需要 |

## Quick Start

### 1. 配置 OpenAI API Key
```bash
cd backend
cp .env.example .env
# 编辑 .env 填入 OPENAI_API_KEY
```

### 2. 启动后端
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

### 3. 启动前端（新终端）
```bash
cd frontend
npm install
npm run dev
```

### 4. 访问
- 前端: http://localhost:5173
- API 文档: http://localhost:8000/docs

## Test Results (Phase 4)
| Test | Status |
|------|--------|
| 后端启动 + 数据库初始化 | ✓ |
| 创建文档 API | ✓ |
| 列出文档 API | ✓ |
| 获取文档 API | ✓ |
| 更新文档 + 自动版本创建 | ✓ |
| 版本历史查询 | ✓ |
| 全文搜索 | ✓ |
| 健康检查 | ✓ |
| 前端 build (1659 modules) | ✓ |
| 未配置 OpenAI Key 时的优雅降级 | ✓ |

## Issues Encountered
| Issue | Resolution |
|-------|------------|
| OpenAI 未配置时创建文档报 500 错误 | 添加配置检测，vector indexing 降级处理 |

## Resources
- FastAPI: https://fastapi.tiangolo.com/
- ChromaDB: https://docs.trychroma.com/
- OpenAI API: https://platform.openai.com/docs
- Vue 3: https://vuejs.org/
- Element Plus: https://element-plus.org/
- SQLite FTS5: https://www.sqlite.org/fts5.html

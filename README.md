# Math Dataset Pipeline

数学推理数据资产管理工具 - 轻量级数据集管理系统

## 📋 项目概述

本项目是一个轻量级的 Math Dataset Pipeline，用于结构化存储、管理、验证和处理数学推理相关数据。

**核心职责**：
- ✅ 数学题结构化存储
- ✅ 数学条件管理
- ✅ 条件性质记录
- ✅ 多种解法管理
- ✅ 推理过程追踪
- ✅ 历史经验积累

**不负责**：
- ❌ 生成数学题目
- ❌ 生成解题方法
- ❌ 生成推理过程

数据来源将由外部提供（人工整理、LLM 生成、开源数据集、Agent 运行记录等）。

## 🏗️ 技术栈

- **语言**: Python 3.10+
- **Web 框架**: FastAPI
- **数据验证**: Pydantic v2 + JSON Schema
- **部署**: Docker + Uvicorn

## 📦 安装和部署

### 本地开发环境

```bash
# 克隆项目
git clone <repository-url>
cd math-dataset-pipeline

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑.env 文件配置参数

# 运行服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Docker 部署

```bash
# 构建镜像
docker build -t math-dataset-pipeline .

# 运行容器
docker run -d \
  -p 8000:8000 \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/logs:/app/logs \
  --name math-pipeline \
  math-dataset-pipeline
```

## 📁 项目结构

```
math-dataset-pipeline/
├── app/                         # 应用主目录
│   ├── __init__.py
│   ├── main.py                  # FastAPI 应用入口
│   ├── models/                  # Pydantic 数据模型
│   │   ├── __init__.py
│   │   ├── problem.py          # 数学问题模型
│   │   ├── condition.py        # 条件模型
│   │   ├── property.py         # 性质模型
│   │   ├── solution.py         # 解法模型
│   │   ├── reasoning.py        # 推理模型
│   │   └── experience.py       # 经验模型
│   ├── schemas/                 # JSON Schema 定义
│   │   ├── __init__.py
│   │   ├── problem.json
│   │   ├── condition.json
│   │   ├── solution.json
│   │   └── experience.json
│   ├── services/                # 业务逻辑层
│   │   ├── __init__.py
│   │   ├── storage.py          # 存储服务
│   │   ├── validator.py        # 验证服务
│   │   └── processor.py        # 处理服务
│   ├── api/                     # API 路由
│   │   ├── __init__.py
│   │   ├── problems.py         # 问题 API
│   │   ├── conditions.py       # 条件 API
│   │   ├── solutions.py        # 解法 API
│   │   ├── experiences.py      # 经验 API
│   │   └── health.py           # 健康检查
│   └── utils/                   # 工具函数
│       ├── __init__.py
│       └── helpers.py
├── data/                        # 数据存储目录
│   ├── problems/
│   ├── conditions/
│   ├── properties/
│   ├── solutions/
│   ├── reasonings/
│   └── experiences/
├── logs/                        # 日志目录
├── tests/                       # 测试目录
├── requirements.txt
├── .env.example
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## 🔌 API 接口说明

### 基础 URL

- 开发环境：`http://localhost:8000`
- 生产环境：根据实际部署地址

### 主要端点

#### 1. 健康检查
- `GET /health` - 服务健康状态

#### 2. 数学问题 (Problems)
- `POST /api/problems` - 创建数学问题
- `GET /api/problems` - 获取所有问题
- `GET /api/problems/{problem_id}` - 获取单个问题
- `PUT /api/problems/{problem_id}` - 更新问题
- `DELETE /api/problems/{problem_id}` - 删除问题

#### 3. 条件 (Conditions)
- `POST /api/conditions` - 添加条件
- `GET /api/conditions?problem_id={id}` - 按问题查询条件
- `PUT /api/conditions/{condition_id}` - 更新条件
- `DELETE /api/conditions/{condition_id}` - 删除条件

#### 4. 解法 (Solutions)
- `POST /api/solutions` - 添加解法
- `GET /api/solutions?problem_id={id}` - 获取问题的所有解法
- `DELETE /api/solutions/{solution_id}` - 删除解法

#### 5. 经验 (Experiences)
- `POST /api/experiences` - 添加经验
- `GET /api/experiences` - 获取所有经验
- `GET /api/experiences?type={type}` - 按类型筛选经验

### 响应格式统一

成功响应：
```json
{
  "success": true,
  "data": { ... },
  "message": "操作成功"
}
```

错误响应：
```json
{
  "success": false,
  "error": "错误详情",
  "code": "ERROR_CODE",
  "details": [ ... ]
}
```

## 🧪 测试

```bash
# 运行所有测试
pytest tests/ -v

# 覆盖率测试
pytest tests/ -v --cov=app --cov-report=html
```

## 📊 数据模型说明

### MathProblem (数学问题)
- `problem_id`: 唯一标识符
- `content`: 题目内容
- `difficulty`: 难度等级 (EASY/MEDIUM/HARD)
- `tags`: 标签列表
- `source`: 数据来源
- `metadata`: 元数据

### Condition (数学条件)
- `condition_id`: 唯一标识符
- `problem_id`: 关联的问题 ID
- `content`: 条件内容
- `type`: 条件类型
- `properties`: 关联的性质列表

### Solution (解法)
- `solution_id`: 唯一标识符
- `problem_id`: 关联的问题 ID
- `method_name`: 方法名称
- `steps`: 步骤序列
- `is_optimal`: 是否为最优解

### Experience (历史经验)
- `experience_id`: 唯一标识符
- `type`: 经验类型
- `insight`: 关键洞察
- `applications`: 应用场景
- `tags`: 标签

## 🔐 安全与权限

当前版本为轻量级设计，不包含复杂的权限控制。后续可根据需要添加：
- API Key 认证
- JWT Token 验证
- 访问控制列表

## 📝 开发原则

1. **数据隔离**: 只负责存储和管理，不生成数学内容
2. **可扩展性**: 支持多种数据来源接入
3. **可验证性**: 所有数据必须通过 Schema 验证
4. **可追溯性**: 记录数据来源和时间戳
5. **轻量级**: 避免过度设计

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 License

MIT License

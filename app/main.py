"""
FastAPI Application - 数学推理数据资产管理工具
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
from pathlib import Path
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler("logs/math_pipeline.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# 初始化 FastAPI 应用
app = FastAPI(
    title="Math Dataset Pipeline",
    description="数学推理数据资产管理工具 - 结构化存储、管理、验证和处理数学题、解法、推理过程等数据",
    version="0.1.0"
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 开发环境允许所有来源
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 注册路由
from app.api import (
    health_router,
    problems_router,
    conditions_router,
    solutions_router,
    experiences_router,
    reasonings_router,
    properties_router,
)

app.include_router(health_router)
app.include_router(problems_router)
app.include_router(conditions_router)
app.include_router(solutions_router)
app.include_router(experiences_router)
app.include_router(reasonings_router)
app.include_router(properties_router)


@app.get("/", include_in_schema=False)
async def root():
    """根路径重定向到 API 文档"""
    return {
        "service": "Math Dataset Pipeline",
        "version": "0.1.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


# 全局异常处理
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """全局异常处理器"""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": "Internal server error",
            "code": "INTERNAL_ERROR",
            "details": str(exc)
        }
    )


@app.exception_handler(404)
async def not_found_handler(request: Request, exc: Exception):
    """404 异常处理器"""
    return JSONResponse(
        status_code=404,
        content={
            "success": False,
            "error": f"Resource not found: {request.url.path}",
            "code": "NOT_FOUND"
        }
    )


@app.exception_handler(400)
async def validation_exception_handler(request: Request, exc: Exception):
    """400 异常处理器（验证错误）"""
    return JSONResponse(
        status_code=400,
        content={
            "success": False,
            "error": "Validation error",
            "code": "VALIDATION_ERROR",
            "details": str(exc)
        }
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )

"""
Health Check API - 健康检查端点
"""

from fastapi import APIRouter
from typing import Dict


router = APIRouter()


@router.get("/health")
async def health_check() -> Dict:
    """
    服务健康检查
    
    Returns:
        服务状态信息
    """
    return {
        "status": "healthy",
        "service": "Math Dataset Pipeline",
        "version": "0.1.0"
    }

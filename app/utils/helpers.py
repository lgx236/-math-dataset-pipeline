"""
Utils Helpers - 工具函数实现
提供通用的辅助功能
"""

import uuid
from datetime import datetime


def generate_id(prefix: str = "") -> str:
    """
    生成唯一标识符
    
    Args:
        prefix: 前缀字符串
        
    Returns:
        格式化的唯一 ID
    """
    timestamp = datetime.utcnow().strftime("%Y%m%d")
    random_part = uuid.uuid4().hex[:6]
    
    if prefix:
        return f"{prefix}_{timestamp}_{random_part}"
    return f"{timestamp}_{random_part}"


def timestamp_now() -> datetime:
    """
    获取当前 UTC 时间戳
    
    Returns:
        datetime 对象
    """
    return datetime.utcnow()

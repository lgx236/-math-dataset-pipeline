"""
Condition Model - 数学条件模型
管理数学问题的前提条件和约束条件
"""

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, field_validator


class Condition(BaseModel):
    """条件完整模型"""
    
    condition_id: str = Field(..., description="条件唯一标识符", 
                             example="cond_20260808_xyz789")
    problem_id: str = Field(..., description="关联的问题 ID")
    content: str = Field(..., description="条件内容描述", min_length=1)
    condition_type: str = Field(default="basic", description="条件类型")
    properties: Optional[List[str]] = Field(default=None, description="关联的性质 ID 列表")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="更新时间")


class ConditionCreate(BaseModel):
    """创建条件的请求模型"""
    
    problem_id: str = Field(..., description="关联的问题 ID")
    content: str = Field(..., description="条件内容描述", min_length=1)
    condition_type: Optional[str] = Field(default="basic", description="条件类型")
    properties: Optional[List[str]] = Field(default=None, description="关联的性质 ID 列表")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")
    
    @field_validator('properties')
    @classmethod
    def validate_properties(cls, v):
        """验证性质列表格式"""
        if v is None:
            return []
        for prop in v:
            if not isinstance(prop, str):
                raise ValueError("All properties must be strings")
        return list(set(v))


class ConditionUpdate(BaseModel):
    """更新条件的请求模型"""
    
    content: Optional[str] = Field(default=None, description="条件内容描述")
    condition_type: Optional[str] = Field(default=None, description="条件类型")
    properties: Optional[List[str]] = Field(default=None, description="关联的性质 ID 列表")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")
    
    @field_validator('properties')
    @classmethod
    def validate_properties(cls, v):
        """验证性质列表格式"""
        if v is None:
            return None
        for prop in v:
            if not isinstance(prop, str):
                raise ValueError("All properties must be strings")
        return list(set(v))

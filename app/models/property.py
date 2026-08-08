"""
Property Model - 条件性质模型
描述条件的各种性质和属性
"""

from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel, Field


class Property(BaseModel):
    """性质完整模型"""
    
    property_id: str = Field(..., description="性质唯一标识符", 
                            example="prop_20260801_prop123")
    condition_id: str = Field(..., description="关联的条件 ID")
    content: str = Field(..., description="性质描述内容", min_length=1)
    property_type: str = Field(default="logical", description="性质类型")
    inference_rule: Optional[str] = Field(default=None, description="推导规则")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="更新时间")


class PropertyCreate(BaseModel):
    """创建性质的请求模型"""
    
    condition_id: str = Field(..., description="关联的条件 ID")
    content: str = Field(..., description="性质描述内容", min_length=1)
    property_type: Optional[str] = Field(default="logical", description="性质类型")
    inference_rule: Optional[str] = Field(default=None, description="推导规则")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")


class PropertyUpdate(BaseModel):
    """更新性质的请求模型"""
    
    content: Optional[str] = Field(default=None, description="性质描述内容")
    property_type: Optional[str] = Field(default=None, description="性质类型")
    inference_rule: Optional[str] = Field(default=None, description="推导规则")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")

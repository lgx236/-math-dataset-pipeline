"""
Reasoning Model - 推理过程模型
管理解题过程中的推理链条和逻辑关系
"""

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class ReasoningLink(BaseModel):
    """推理链接模型"""
    
    link_type: str = Field(..., description="链接类型", 
                          examples=["implies", "equivalent", "supports", "contradicts"])
    target_id: str = Field(..., description="目标 ID（推理节点或外部实体）")
    description: Optional[str] = Field(default=None, description="链接描述")


class Reasoning(BaseModel):
    """推理完整模型"""
    
    reasoning_id: str = Field(..., description="推理唯一标识符", 
                            example="reas_20260801_reas789")
    solution_id: str = Field(..., description="关联的解法 ID")
    step_number: int = Field(..., description="关联的步骤序号")
    content: str = Field(..., description="推理内容描述", min_length=1)
    reasoning_type: str = Field(default="deductive", description="推理类型")
    links: Optional[List[ReasoningLink]] = Field(default=None, description="推理链接")
    confidence: Optional[float] = Field(default=None, ge=0.0, le=1.0, 
                                       description="置信度 (0-1)")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="更新时间")


class ReasoningCreate(BaseModel):
    """创建推理的请求模型"""
    
    solution_id: str = Field(..., description="关联的解法 ID")
    step_number: int = Field(..., description="关联的步骤序号")
    content: str = Field(..., description="推理内容描述", min_length=1)
    reasoning_type: Optional[str] = Field(default="deductive", description="推理类型")
    links: Optional[List[ReasoningLink]] = Field(default=None, description="推理链接")
    confidence: Optional[float] = Field(default=None, ge=0.0, le=1.0, 
                                       description="置信度 (0-1)")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")


class ReasoningUpdate(BaseModel):
    """更新推理的请求模型"""
    
    content: Optional[str] = Field(default=None, description="推理内容描述")
    reasoning_type: Optional[str] = Field(default=None, description="推理类型")
    links: Optional[List[ReasoningLink]] = Field(default=None, description="推理链接")
    confidence: Optional[float] = Field(default=None, ge=0.0, le=1.0, 
                                       description="置信度 (0-1)")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")

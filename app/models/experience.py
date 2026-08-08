"""
Experience Model - 历史经验模型
记录数学解题过程中的经验和教训
"""

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class Experience(BaseModel):
    """经验完整模型"""
    
    experience_id: str = Field(..., description="经验唯一标识符", 
                             example="exp_20260801_exp001")
    type: str = Field(..., description="经验类型", 
                     examples=["tip", "trick", "pitfall", "theorem", "pattern"])
    title: str = Field(..., description="经验标题", min_length=1)
    insight: str = Field(..., description="关键洞察内容", min_length=1)
    applications: List[str] = Field(default=[], description="应用场景描述")
    tags: List[str] = Field(default=[], description="标签列表")
    related_problems: Optional[List[str]] = Field(default=None, 
                                                 description="相关题目 ID 列表")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="更新时间")


class ExperienceCreate(BaseModel):
    """创建经验的请求模型"""
    
    type: str = Field(..., description="经验类型")
    title: str = Field(..., description="经验标题", min_length=1)
    insight: str = Field(..., description="关键洞察内容", min_length=1)
    applications: Optional[List[str]] = Field(default=[], description="应用场景描述")
    tags: Optional[List[str]] = Field(default=[], description="标签列表")
    related_problems: Optional[List[str]] = Field(default=None, 
                                                 description="相关题目 ID 列表")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")


class ExperienceUpdate(BaseModel):
    """更新经验的请求模型"""
    
    title: Optional[str] = Field(default=None, description="经验标题")
    insight: Optional[str] = Field(default=None, description="关键洞察内容")
    applications: Optional[List[str]] = Field(default=None, description="应用场景描述")
    tags: Optional[List[str]] = Field(default=None, description="标签列表")
    related_problems: Optional[List[str]] = Field(default=None, 
                                                 description="相关题目 ID 列表")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")

"""
Math Problem Model - 数学问题模型
负责管理数学题目的基本信息、元数据和来源追溯
"""

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, field_validator


class MathProblem(BaseModel):
    """数学问题完整模型"""
    
    problem_id: str = Field(..., description="问题唯一标识符", example="prob_20260808_abc123")
    content: str = Field(..., description="题目内容描述", min_length=1)
    difficulty: str = Field(default="MEDIUM", description="难度等级", 
                          pattern="^(EASY|MEDIUM|HARD)$")
    tags: List[str] = Field(default=[], description="标签列表")
    source: str = Field(..., description="数据来源", 
                       examples=["人工整理", "LLM 生成", "开源数据集", "Agent 运行记录"])
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="更新时间")
    
    @field_validator('metadata')
    @classmethod
    def validate_metadata(cls, v):
        """验证元数据格式"""
        if v is None:
            return {}
        if isinstance(v, dict):
            return v
        raise ValueError("metadata must be a dictionary or None")


class ProblemCreate(BaseModel):
    """创建数学问题的请求模型"""
    
    content: str = Field(..., description="题目内容描述", min_length=1)
    difficulty: Optional[str] = Field(default="MEDIUM", description="难度等级")
    tags: Optional[List[str]] = Field(default=[], description="标签列表")
    source: str = Field(..., description="数据来源")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")
    
    @field_validator('difficulty')
    @classmethod
    def validate_difficulty(cls, v):
        """验证难度等级"""
        if v is None:
            return "MEDIUM"
        valid_difficulties = ["EASY", "MEDIUM", "HARD"]
        if v.upper() not in valid_difficulties:
            raise ValueError(f"difficulty must be one of {valid_difficulties}")
        return v.upper()
    
    @field_validator('tags')
    @classmethod
    def validate_tags(cls, v):
        """验证标签格式"""
        if v is None:
            return []
        for tag in v:
            if not isinstance(tag, str) or len(tag.strip()) == 0:
                raise ValueError("All tags must be non-empty strings")
        return list(set(v))  # 去重


class ProblemUpdate(BaseModel):
    """更新数学问题的请求模型"""
    
    content: Optional[str] = Field(default=None, description="题目内容描述")
    difficulty: Optional[str] = Field(default=None, description="难度等级")
    tags: Optional[List[str]] = Field(default=None, description="标签列表")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")
    
    @field_validator('difficulty')
    @classmethod
    def validate_difficulty(cls, v):
        """验证难度等级"""
        if v is None:
            return None
        valid_difficulties = ["EASY", "MEDIUM", "HARD"]
        if v.upper() not in valid_difficulties:
            raise ValueError(f"difficulty must be one of {valid_difficulties}")
        return v.upper()

"""
Solution Model - 解法模型
管理多种解题方法和步骤
"""

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class SolutionStep(BaseModel):
    """解题步骤模型"""
    
    step_number: int = Field(..., description="步骤序号")
    content: str = Field(..., description="步骤内容描述", min_length=1)
    justification: Optional[str] = Field(default=None, description="步骤依据或理由")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")
    
    class Config:
        extra = "allow"


class Solution(BaseModel):
    """解法完整模型"""
    
    solution_id: str = Field(..., description="解法唯一标识符", 
                            example="sol_20260808_sol456")
    problem_id: str = Field(..., description="关联的问题 ID")
    method_name: str = Field(..., description="方法名称")
    steps: List[SolutionStep] = Field(..., description="步骤序列")
    is_optimal: bool = Field(default=False, description="是否为最优解")
    complexity: Optional[str] = Field(default=None, description="复杂度分析")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="创建时间")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="更新时间")


class SolutionCreate(BaseModel):
    """创建解法的请求模型"""
    
    problem_id: str = Field(..., description="关联的问题 ID")
    method_name: str = Field(..., description="方法名称", min_length=1)
    steps: List[SolutionStep] = Field(..., description="步骤序列")
    is_optimal: Optional[bool] = Field(default=False, description="是否为最优解")
    complexity: Optional[str] = Field(default=None, description="复杂度分析")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")


class SolutionUpdate(BaseModel):
    """更新解法的请求模型"""
    
    method_name: Optional[str] = Field(default=None, description="方法名称")
    steps: Optional[List[SolutionStep]] = Field(default=None, description="步骤序列")
    is_optimal: Optional[bool] = Field(default=None, description="是否为最优解")
    complexity: Optional[str] = Field(default=None, description="复杂度分析")
    metadata: Optional[Dict[str, Any]] = Field(default=None, description="扩展元数据")

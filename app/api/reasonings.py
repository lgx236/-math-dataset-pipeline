"""
Reasonings API - 推理过程管理接口
"""

from fastapi import APIRouter, HTTPException, status
from typing import List
from app.models.reasoning import Reasoning, ReasoningCreate, ReasoningLink
from app.services.storage import StorageService
from app.utils.helpers import generate_id


router = APIRouter(prefix="/api/reasonings", tags=["reasonings"])


@router.post("", response_model=Reasoning, status_code=status.HTTP_201_CREATED)
async def create_reasoning(reasoning_data: ReasoningCreate):
    """
    添加新的推理过程
    
    Args:
        reasoning_data: 推理数据
        
    Returns:
        创建的推理对象
    """
    storage = StorageService()
    
    reasoning_id = generate_id("reas")
    
    reasoning_dict = reasoning_data.model_dump()
    reasoning_dict["reasoning_id"] = reasoning_id
    reasoning_dict["links"] = reasoning_data.links or []
    reasoning_dict["metadata"] = reasoning_data.metadata or {}
    
    try:
        from app.services.validator import ValidatorService
        validator = ValidatorService()
        valid, errors = validator.validate_all(reasoning_dict)
        
        if not valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"errors": errors}
            )
        
        storage.save("reasonings", reasoning_dict)
        
        return Reasoning(**reasoning_dict)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("", response_model=List[Reasoning])
async def list_reasonings(solution_id: str = None):
    """
    获取所有推理列表
    
    Args:
        solution_id: 按解法过滤
        
    Returns:
        推理列表
    """
    storage = StorageService()
    
    if solution_id:
        reasonings = storage.query("reasonings", {"solution_id": solution_id})
    else:
        reasonings = storage.list_all("reasonings")
    
    return [Reasoning(**r) for r in reasonings]


@router.get("/{reasoning_id}", response_model=Reasoning)
async def get_reasoning(reasoning_id: str):
    """
    获取单个推理详情
    
    Args:
        reasoning_id: 推理 ID
        
    Returns:
        推理对象
    """
    storage = StorageService()
    reasoning = storage.find_by_id("reasonings", reasoning_id)
    
    if not reasoning:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reasoning not found"
        )
    
    return Reasoning(**reasoning)


@router.delete("/{reasoning_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_reasoning(reasoning_id: str):
    """
    删除推理
    
    Args:
        reasoning_id: 推理 ID
        
    Returns:
        无内容响应
    """
    storage = StorageService()
    success = storage.delete("reasonings", reasoning_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reasoning not found"
        )

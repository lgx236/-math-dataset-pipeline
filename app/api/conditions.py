"""
Conditions API - 条件管理接口
"""

from fastapi import APIRouter, HTTPException, status
from typing import List
from app.models.condition import Condition, ConditionCreate
from app.services.storage import StorageService
from app.utils.helpers import generate_id


router = APIRouter(prefix="/api/conditions", tags=["conditions"])


@router.post("", response_model=Condition, status_code=status.HTTP_201_CREATED)
async def create_condition(condition_data: ConditionCreate):
    """
    添加新的数学条件
    
    Args:
        condition_data: 条件数据
        
    Returns:
        创建的条件对象
    """
    storage = StorageService()
    
    # 生成条件 ID
    condition_id = generate_id("cond")
    
    condition_dict = condition_data.model_dump()
    condition_dict["condition_id"] = condition_id
    condition_dict["properties"] = condition_data.properties or []
    condition_dict["metadata"] = condition_data.metadata or {}
    
    try:
        from app.services.validator import ValidatorService
        validator = ValidatorService()
        valid, errors = validator.validate_condition(condition_dict)
        
        if not valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"errors": errors}
            )
        
        storage.save("conditions", condition_dict)
        
        return Condition(**condition_dict)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("", response_model=List[Condition])
async def list_conditions(problem_id: str = None):
    """
    获取所有条件列表
    
    Args:
        problem_id: 按问题过滤
        
    Returns:
        条件列表
    """
    storage = StorageService()
    
    if problem_id:
        conditions = storage.query("conditions", {"problem_id": problem_id})
    else:
        conditions = storage.list_all("conditions")
    
    return [Condition(**c) for c in conditions]


@router.get("/{condition_id}", response_model=Condition)
async def get_condition(condition_id: str):
    """
    获取单个条件详情
    
    Args:
        condition_id: 条件 ID
        
    Returns:
        条件对象
    """
    storage = StorageService()
    condition = storage.find_by_id("conditions", condition_id)
    
    if not condition:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Condition not found"
        )
    
    return Condition(**condition)


@router.delete("/{condition_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_condition(condition_id: str):
    """
    删除条件
    
    Args:
        condition_id: 条件 ID
        
    Returns:
        无内容响应
    """
    storage = StorageService()
    success = storage.delete("conditions", condition_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Condition not found"
        )

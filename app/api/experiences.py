"""
Experiences API - 历史经验管理接口
"""

from fastapi import APIRouter, HTTPException, status
from typing import List
from app.models.experience import Experience, ExperienceCreate
from app.services.storage import StorageService
from app.utils.helpers import generate_id


router = APIRouter(prefix="/api/experiences", tags=["experiences"])


@router.post("", response_model=Experience, status_code=status.HTTP_201_CREATED)
async def create_experience(experience_data: ExperienceCreate):
    """
    添加新的经验
    
    Args:
        experience_data: 经验数据
        
    Returns:
        创建的经验对象
    """
    storage = StorageService()
    
    experience_id = generate_id("exp")
    
    experience_dict = experience_data.model_dump()
    experience_dict["experience_id"] = experience_id
    experience_dict["applications"] = experience_data.applications or []
    experience_dict["tags"] = experience_data.tags or []
    experience_dict["metadata"] = experience_data.metadata or {}
    
    try:
        from app.services.validator import ValidatorService
        validator = ValidatorService()
        valid, errors = validator.validate_experience(experience_dict)
        
        if not valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"errors": errors}
            )
        
        storage.save("experiences", experience_dict)
        
        return Experience(**experience_dict)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("", response_model=List[Experience])
async def list_experiences(exp_type: str = None, tag: str = None):
    """
    获取所有经验列表
    
    Args:
        exp_type: 按类型过滤
        tag: 按标签过滤
        
    Returns:
        经验列表
    """
    storage = StorageService()
    experiences = storage.list_all("experiences")
    
    filtered_experiences = []
    for exp in experiences:
        if exp_type and exp.get("type") != exp_type:
            continue
        if tag and tag not in exp.get("tags", []):
            continue
        
        filtered_experiences.append(Experience(**exp))
    
    return filtered_experiences


@router.get("/{experience_id}", response_model=Experience)
async def get_experience(experience_id: str):
    """
    获取单个经验详情
    
    Args:
        experience_id: 经验 ID
        
    Returns:
        经验对象
    """
    storage = StorageService()
    experience = storage.find_by_id("experiences", experience_id)
    
    if not experience:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Experience not found"
        )
    
    return Experience(**experience)


@router.delete("/{experience_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_experience(experience_id: str):
    """
    删除经验
    
    Args:
        experience_id: 经验 ID
        
    Returns:
        无内容响应
    """
    storage = StorageService()
    success = storage.delete("experiences", experience_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Experience not found"
        )

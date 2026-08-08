"""
Properties API - 条件性质管理接口
"""

from fastapi import APIRouter, HTTPException, status
from typing import List
from app.models.property import Property, PropertyCreate
from app.services.storage import StorageService
from app.utils.helpers import generate_id


router = APIRouter(prefix="/api/properties", tags=["properties"])


@router.post("", response_model=Property, status_code=status.HTTP_201_CREATED)
async def create_property(property_data: PropertyCreate):
    """
    添加新的性质
    
    Args:
        property_data: 性质数据
        
    Returns:
        创建的属性对象
    """
    storage = StorageService()
    
    property_id = generate_id("prop")
    
    property_dict = property_data.model_dump()
    property_dict["property_id"] = property_id
    property_dict["metadata"] = property_data.metadata or {}
    
    try:
        from app.services.validator import ValidatorService
        validator = ValidatorService()
        
        # Properties 没有单独的文件 schema，使用 validate_all 进行基本验证
        valid, errors = validator.validate_all(property_dict)
        
        if not valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"errors": errors}
            )
        
        storage.save("properties", property_dict)
        
        return Property(**property_dict)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("", response_model=List[Property])
async def list_properties(condition_id: str = None):
    """
    获取所有性质列表
    
    Args:
        condition_id: 按条件过滤
        
    Returns:
        性质列表
    """
    storage = StorageService()
    
    if condition_id:
        properties = storage.query("properties", {"condition_id": condition_id})
    else:
        properties = storage.list_all("properties")
    
    return [Property(**p) for p in properties]


@router.get("/{property_id}", response_model=Property)
async def get_property(property_id: str):
    """
    获取单个性质详情
    
    Args:
        property_id: 性质 ID
        
    Returns:
        性质对象
    """
    storage = StorageService()
    property = storage.find_by_id("properties", property_id)
    
    if not property:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Property not found"
        )
    
    return Property(**property)


@router.delete("/{property_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_property(property_id: str):
    """
    删除性质
    
    Args:
        property_id: 性质 ID
        
    Returns:
        无内容响应
    """
    storage = StorageService()
    success = storage.delete("properties", property_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Property not found"
        )

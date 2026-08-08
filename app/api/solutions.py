"""
Solutions API - 解法管理接口
"""

from fastapi import APIRouter, HTTPException, status
from typing import List
from app.models.solution import Solution, SolutionCreate
from app.services.storage import StorageService
from app.utils.helpers import generate_id


router = APIRouter(prefix="/api/solutions", tags=["solutions"])


@router.post("", response_model=Solution, status_code=status.HTTP_201_CREATED)
async def create_solution(solution_data: SolutionCreate):
    """
    添加新的解题方法
    
    Args:
        solution_data: 解法数据
        
    Returns:
        创建的解法对象
    """
    storage = StorageService()
    
    solution_id = generate_id("sol")
    
    solution_dict = solution_data.model_dump()
    solution_dict["solution_id"] = solution_id
    solution_dict["metadata"] = solution_data.metadata or {}
    
    try:
        from app.services.validator import ValidatorService
        validator = ValidatorService()
        valid, errors = validator.validate_solution(solution_dict)
        
        if not valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"errors": errors}
            )
        
        storage.save("solutions", solution_dict)
        
        return Solution(**solution_dict)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("", response_model=List[Solution])
async def list_solutions(problem_id: str = None):
    """
    获取所有解法列表
    
    Args:
        problem_id: 按问题过滤
        
    Returns:
        解法列表
    """
    storage = StorageService()
    
    if problem_id:
        solutions = storage.query("solutions", {"problem_id": problem_id})
    else:
        solutions = storage.list_all("solutions")
    
    return [Solution(**s) for s in solutions]


@router.get("/{solution_id}", response_model=Solution)
async def get_solution(solution_id: str):
    """
    获取单个解法详情
    
    Args:
        solution_id: 解法 ID
        
    Returns:
        解法对象
    """
    storage = StorageService()
    solution = storage.find_by_id("solutions", solution_id)
    
    if not solution:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Solution not found"
        )
    
    return Solution(**solution)


@router.delete("/{solution_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_solution(solution_id: str):
    """
    删除解法
    
    Args:
        solution_id: 解法 ID
        
    Returns:
        无内容响应
    """
    storage = StorageService()
    success = storage.delete("solutions", solution_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Solution not found"
        )

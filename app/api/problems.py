"""
Problems API - 数学问题管理接口
"""

from fastapi import APIRouter, HTTPException, status
from typing import List, Dict, Any
from app.models.problem import MathProblem, ProblemCreate, ProblemUpdate
from app.services.storage import StorageService
from app.utils.helpers import generate_id


router = APIRouter(prefix="/api/problems", tags=["problems"])


@router.post("", response_model=MathProblem, status_code=status.HTTP_201_CREATED)
async def create_problem(problem_data: ProblemCreate):
    """
    创建新的数学问题
    
    Args:
        problem_data: 问题创建数据
        
    Returns:
        创建的问题对象
    """
    storage = StorageService()
    
    # 生成问题 ID
    problem_id = generate_id("prob")
    
    # 构建完整问题对象
    problem_dict = problem_data.model_dump()
    problem_dict["problem_id"] = problem_id
    problem_dict["source"] = problem_data.source
    problem_dict["tags"] = problem_data.tags or []
    problem_dict["metadata"] = problem_data.metadata or {}
    
    try:
        # 验证数据
        from app.services.validator import ValidatorService
        validator = ValidatorService()
        valid, errors = validator.validate_problem(problem_dict)
        
        if not valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"errors": errors}
            )
        
        # 保存数据
        storage.save("problems", problem_dict)
        
        return MathProblem(**problem_dict)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get("", response_model=List[MathProblem])
async def list_problems(difficulty: str = None, source: str = None, tag: str = None):
    """
    获取所有数学问题列表
    
    Args:
        difficulty: 难度过滤 (可选)
        source: 来源过滤 (可选)
        tag: 标签过滤 (可选)
        
    Returns:
        问题列表
    """
    storage = StorageService()
    problems = storage.list_all("problems")
    
    # 应用过滤条件
    filtered_problems = []
    for problem in problems:
        if difficulty and problem.get("difficulty") != difficulty:
            continue
        if source and problem.get("source") != source:
            continue
        if tag and tag not in problem.get("tags", []):
            continue
        
        filtered_problems.append(MathProblem(**problem))
    
    return filtered_problems


@router.get("/{problem_id}", response_model=MathProblem)
async def get_problem(problem_id: str):
    """
    获取单个数学问题详情
    
    Args:
        problem_id: 问题 ID
        
    Returns:
        问题对象
    """
    storage = StorageService()
    problem = storage.find_by_id("problems", problem_id)
    
    if not problem:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Problem not found"
        )
    
    return MathProblem(**problem)


@router.put("/{problem_id}", response_model=MathProblem)
async def update_problem(problem_id: str, problem_data: ProblemUpdate):
    """
    更新数学问题
    
    Args:
        problem_id: 问题 ID
        problem_data: 更新的字段
        
    Returns:
        更新后的问题对象
    """
    storage = StorageService()
    
    # 查找现有问题
    existing = storage.find_by_id("problems", problem_id)
    if not existing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Problem not found"
        )
    
    # 合并更新字段
    updates = problem_data.model_dump(exclude_unset=True)
    updated_data = {**existing, **updates}
    updated_data["updated_at"] = problem_data.updated_at.isoformat() if hasattr(problem_data, 'updated_at') else existing.get("updated_at")
    
    try:
        # 重新验证
        from app.services.validator import ValidatorService
        validator = ValidatorService()
        valid, errors = validator.validate_problem(updated_data)
        
        if not valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"errors": errors}
            )
        
        # 保存更新
        storage.save("problems", updated_data)
        
        return MathProblem(**updated_data)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.delete("/{problem_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_problem(problem_id: str):
    """
    删除数学问题
    
    Args:
        problem_id: 问题 ID
        
    Returns:
        无内容响应
    """
    storage = StorageService()
    
    success = storage.delete("problems", problem_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Problem not found"
        )

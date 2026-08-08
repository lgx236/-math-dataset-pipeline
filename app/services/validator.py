"""
Validator Service - 验证服务
使用 Pydantic 和 JSON Schema 验证数据合法性
"""

import json
from pathlib import Path
from typing import Dict, Any, List, Tuple
from pydantic import ValidationError, create_model
from pydantic.v1 import validate_model
import jsonschema
from jsonschema import Draft7Validator, ValidationError as SchemaValidationError


class ValidatorService:
    """数据验证服务"""
    
    def __init__(self, schemas_dir: str = "./app/schemas"):
        """
        初始化验证服务
        
        Args:
            schemas_dir: JSON Schema 文件目录
        """
        self.schemas_dir = Path(schemas_dir)
        self._schemas = {}
        self._load_schemas()
    
    def _load_schemas(self):
        """加载所有 JSON Schema 文件"""
        if not self.schemas_dir.exists():
            return
        
        for schema_file in self.schemas_dir.glob("*.json"):
            try:
                with open(schema_file, 'r', encoding='utf-8') as f:
                    schema_name = schema_file.stem
                    self._schemas[schema_name] = json.load(f)
            except Exception as e:
                print(f"Error loading schema {schema_file}: {e}")
    
    def validate_with_pydantic(self, model_class, data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        使用 Pydantic 模型验证数据
        
        Args:
            model_class: Pydantic 模型类
            data: 待验证数据
            
        Returns:
            (是否通过验证，错误列表)
        """
        try:
            # 创建模型实例（会自动验证）
            instance = model_class(**data)
            return True, []
        except ValidationError as e:
            errors = []
            for error in e.errors():
                field = ".".join(str(loc) for loc in error['loc'])
                msg = error['msg']
                errors.append(f"{field}: {msg}")
            return False, errors
    
    def validate_with_json_schema(self, schema_name: str, data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        使用 JSON Schema 验证数据
        
        Args:
            schema_name: Schema 名称 (对应文件名不含后缀)
            data: 待验证数据
            
        Returns:
            (是否通过验证，错误列表)
        """
        if schema_name not in self._schemas:
            return False, [f"Schema '{schema_name}' not found"]
        
        schema = self._schemas[schema_name]
        
        try:
            validator = Draft7Validator(schema)
            errors = list(validator.iter_errors(data))
            
            if not errors:
                return True, []
            
            error_messages = []
            for error in errors:
                path = ".".join(str(p) for p in error.path) if error.path else "root"
                msg = error.message
                error_messages.append(f"{path}: {msg}")
            
            return False, error_messages
        except Exception as e:
            return False, [f"Validation error: {str(e)}"]
    
    def validate_problem(self, data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """验证数学问题数据"""
        from app.models.problem import MathProblem
        
        # Pydantic 验证
        valid, errors = self.validate_with_pydantic(MathProblem, data)
        if not valid:
            return False, errors
        
        # JSON Schema 验证
        valid, errors = self.validate_with_json_schema("problem", data)
        return valid, errors
    
    def validate_condition(self, data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """验证条件数据"""
        from app.models.condition import Condition
        
        # Pydantic 验证
        valid, errors = self.validate_with_pydantic(Condition, data)
        if not valid:
            return False, errors
        
        # JSON Schema 验证
        valid, errors = self.validate_with_json_schema("condition", data)
        return valid, errors
    
    def validate_solution(self, data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """验证解法数据"""
        from app.models.solution import Solution
        
        # Pydantic 验证
        valid, errors = self.validate_with_pydantic(Solution, data)
        if not valid:
            return False, errors
        
        # JSON Schema 验证
        valid, errors = self.validate_with_json_schema("solution", data)
        return valid, errors
    
    def validate_experience(self, data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """验证经验数据"""
        from app.models.experience import Experience
        
        # Pydantic 验证
        valid, errors = self.validate_with_pydantic(Experience, data)
        if not valid:
            return False, errors
        
        # JSON Schema 验证
        valid, errors = self.validate_with_json_schema("experience", data)
        return valid, errors
    
    def validate_reasoning(self, data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """验证推理数据（Pydantic 验证）"""
        from app.models.reasoning import Reasoning
        
        # Pydantic 验证
        valid, errors = self.validate_with_pydantic(Reasoning, data)
        return valid, errors
    
    def validate_property(self, data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """验证性质数据（Pydantic 验证）"""
        from app.models.property import Property
        
        # Pydantic 验证
        valid, errors = self.validate_with_pydantic(Property, data)
        return valid, errors
    
    def validate_all(self, data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        综合验证（Pydantic + JSON Schema）
        
        Args:
            data: 待验证数据
            
        Returns:
            (是否通过验证，错误列表)
        """
        # 先做基本结构检查
        if not isinstance(data, dict):
            return False, ["Data must be a dictionary"]
        
        # 根据文档类型选择验证器（检查顺序很重要）
        doc_type = None
        if "reasoning_id" in data:
            doc_type = "reasoning"
        elif "property_id" in data:
            doc_type = "property"
        elif "experience_id" in data:
            doc_type = "experience"
        elif "problem_id" in data:
            doc_type = "problem"
        elif "condition_id" in data:
            doc_type = "condition"
        
        if doc_type == "problem":
            return self.validate_problem(data)
        elif doc_type == "condition":
            return self.validate_condition(data)
        elif doc_type == "solution":
            return self.validate_solution(data)
        elif doc_type == "reasoning":
            return self.validate_reasoning(data)
        elif doc_type == "property":
            return self.validate_property(data)
        
        return False, ["Unknown document type"]

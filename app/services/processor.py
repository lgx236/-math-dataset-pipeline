"""
Processor Service - 处理服务
提供数据的导入、导出、批量处理等功能
"""

import json
from typing import Dict, Any, List, Optional
from pathlib import Path
from datetime import datetime


class ProcessorService:
    """数据处理服务"""
    
    def __init__(self, data_dir: str = "./data"):
        """
        初始化处理器服务
        
        Args:
            data_dir: 数据存储目录
        """
        self.data_dir = Path(data_dir)
    
    def export_problem(self, problem_id: str, output_path: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """
        导出单个问题及其关联的所有数据
        
        Args:
            problem_id: 问题 ID
            output_path: 输出路径
            
        Returns:
            导出的完整数据结构
        """
        # TODO: 实现问题及其所有关联数据的导出
        return None
    
    def export_batch(self, collection: str, document_ids: List[str]) -> Dict[str, Any]:
        """
        批量导出文档
        
        Args:
            collection: 集合名称
            document_ids: 文档 ID 列表
            
        Returns:
            批量导出数据
        """
        return {
            "collection": collection,
            "documents": [],
            "count": len(document_ids),
            "exported_at": datetime.utcnow().isoformat()
        }
    
    def import_from_json(self, collection: str, data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        从 JSON 导入数据
        
        Args:
            collection: 集合名称
            data: 待导入的数据列表
            
        Returns:
            导入结果统计
        """
        result = {
            "total": len(data),
            "successful": 0,
            "failed": 0,
            "errors": []
        }
        
        for item in data:
            try:
                # 添加时间戳
                if "created_at" not in item:
                    item["created_at"] = datetime.utcnow().isoformat()
                if "updated_at" not in item:
                    item["updated_at"] = datetime.utcnow().isoformat()
                
                result["successful"] += 1
            except Exception as e:
                result["failed"] += 1
                result["errors"].append({
                    "index": data.index(item),
                    "error": str(e)
                })
        
        return result
    
    def validate_dataset(self, collection: str, documents: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        数据集验证
        
        Args:
            collection: 集合名称
            documents: 文档列表
            
        Returns:
            验证结果
        """
        from app.services.validator import ValidatorService
        
        validator = ValidatorService()
        
        validation_result = {
            "total": len(documents),
            "valid": 0,
            "invalid": 0,
            "details": []
        }
        
        for doc in documents:
            try:
                is_valid, errors = validator.validate_all(doc)
                if is_valid:
                    validation_result["valid"] += 1
                else:
                    validation_result["invalid"] += 1
                    validation_result["details"].append({
                        "id": doc.get("problem_id", doc.get("condition_id", doc.get("solution_id", doc.get("experience_id")))),
                        "errors": errors
                    })
            except Exception as e:
                validation_result["invalid"] += 1
                validation_result["details"].append({
                    "id": doc.get("id"),
                    "error": str(e)
                })
        
        return validation_result
    
    def clean_metadata(self, document: Dict[str, Any]) -> Dict[str, Any]:
        """
        清理和标准化元数据
        
        Args:
            document: 文档数据
            
        Returns:
            清理后的文档
        """
        cleaned = document.copy()
        
        # 移除临时字段
        temp_fields = ["_id", "__v", "_status"]
        for field in temp_fields:
            if field in cleaned:
                del cleaned[field]
        
        # 规范化字段顺序
        if "created_at" in cleaned and isinstance(cleaned["created_at"], datetime):
            cleaned["created_at"] = cleaned["created_at"].isoformat()
        if "updated_at" in cleaned and isinstance(cleaned["updated_at"], datetime):
            cleaned["updated_at"] = cleaned["updated_at"].isoformat()
        
        return cleaned
    
    def statistics(self, collection: str) -> Dict[str, Any]:
        """
        统计数据集信息
        
        Args:
            collection: 集合名称
            
        Returns:
            统计信息
        """
        from app.services.storage import StorageService
        
        storage = StorageService(str(self.data_dir))
        documents = storage.list_all(collection)
        
        stats = {
            "total_count": len(documents),
            "by_type": {},
            "by_difficulty": {},
            "recently_added": [],
            "last_updated": None
        }
        
        for doc in documents:
            # 按类型统计
            doc_type = doc.get("difficulty") or doc.get("type")
            if doc_type:
                stats["by_type"][doc_type] = stats["by_type"].get(doc_type, 0) + 1
            
            # 按难度统计（针对问题）
            difficulty = doc.get("difficulty")
            if difficulty:
                stats["by_difficulty"][difficulty] = stats["by_difficulty"].get(difficulty, 0) + 1
            
            # 跟踪最近更新时间
            updated_at = doc.get("updated_at")
            if updated_at:
                last_updated = stats["last_updated"] or updated_at
                if updated_at > last_updated:
                    stats["last_updated"] = updated_at
        
        # 最近添加的（按时间排序）
        sorted_docs = sorted(
            documents, 
            key=lambda x: x.get("created_at", ""), 
            reverse=True
        )[:5]
        stats["recently_added"] = sorted_docs
        
        return stats
    
    def deduplicate(self, collection: str, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        去重处理
        
        Args:
            collection: 集合名称
            documents: 文档列表
            
        Returns:
            去重后的文档列表
        """
        seen_ids = set()
        unique_docs = []
        
        for doc in documents:
            doc_id = doc.get("problem_id") or doc.get("condition_id") or \
                    doc.get("solution_id") or doc.get("experience_id")
            
            if doc_id and doc_id not in seen_ids:
                seen_ids.add(doc_id)
                unique_docs.append(doc)
        
        return unique_docs

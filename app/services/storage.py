"""
Storage Service - 存储服务
负责数据的持久化存储（文件系统）
"""

import json
import os
from typing import Optional, List, Dict, Any, TypeVar, Generic
from pathlib import Path
from datetime import datetime

T = TypeVar('T')


class StorageService:
    """文件系统存储服务"""
    
    def __init__(self, data_dir: str = "./data"):
        """
        初始化存储服务
        
        Args:
            data_dir: 数据存储根目录
        """
        self.data_dir = Path(data_dir)
        self._ensure_directories()
    
    def _ensure_directories(self):
        """创建必要的数据目录"""
        directories = [
            "problems",
            "conditions", 
            "properties",
            "solutions",
            "reasonings",
            "experiences"
        ]
        
        for dir_name in directories:
            dir_path = self.data_dir / dir_name
            dir_path.mkdir(parents=True, exist_ok=True)
    
    def _get_file_path(self, collection: str, document_id: str) -> Path:
        """获取文档的文件路径"""
        return self.data_dir / collection / f"{document_id}.json"
    
    def save(self, collection: str, document: Dict[str, Any]) -> bool:
        """
        保存文档到文件
        
        Args:
            collection: 集合名称 (problems/conditions 等)
            document: 文档数据
            
        Returns:
            是否保存成功
        """
        try:
            # 确定使用的文档 ID 字段
            id_field = None
            if collection == "problems":
                id_field = "problem_id"
            elif collection == "conditions":
                id_field = "condition_id"
            elif collection == "properties":
                id_field = "property_id"
            elif collection == "solutions":
                id_field = "solution_id"
            elif collection == "reasonings":
                id_field = "reasoning_id"
            elif collection == "experiences":
                id_field = "experience_id"
            
            document_id = document.get(id_field)
            if not document_id:
                raise ValueError(f"Document missing required ID field: {id_field}")
            
            file_path = self._get_file_path(collection, document_id)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(document, f, ensure_ascii=False, indent=2)
            
            return True
        except Exception as e:
            print(f"Error saving to {collection}/{document.get(id_field) if id_field else 'unknown'}: {e}")
            return False
    
    def find_by_id(self, collection: str, document_id: str) -> Optional[Dict[str, Any]]:
        """
        根据 ID 查找文档
        
        Args:
            collection: 集合名称
            document_id: 文档 ID
            
        Returns:
            文档数据或 None
        """
        file_path = self._get_file_path(collection, document_id)
        
        if not file_path.exists():
            return None
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error reading {collection}/{document_id}: {e}")
            return None
    
    def update(self, collection: str, document_id: str, updates: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        更新文档
        
        Args:
            collection: 集合名称
            document_id: 文档 ID
            updates: 更新字段
            
        Returns:
            更新后的文档或 None
        """
        document = self.find_by_id(collection, document_id)
        
        if document is None:
            return None
        
        # 合并更新字段
        document.update(updates)
        document["updated_at"] = datetime.utcnow().isoformat()
        
        self.save(collection, document)
        
        return document
    
    def delete(self, collection: str, document_id: str) -> bool:
        """
        删除文档
        
        Args:
            collection: 集合名称
            document_id: 文档 ID
            
        Returns:
            是否删除成功
        """
        file_path = self._get_file_path(collection, document_id)
        
        try:
            if file_path.exists():
                file_path.unlink()
                return True
            return False
        except Exception as e:
            print(f"Error deleting {collection}/{document_id}: {e}")
            return False
    
    def list_all(self, collection: str) -> List[Dict[str, Any]]:
        """
        列出所有文档
        
        Args:
            collection: 集合名称
            
        Returns:
            文档列表
        """
        documents = []
        collection_dir = self.data_dir / collection
        
        if not collection_dir.exists():
            return documents
        
        for file_path in collection_dir.glob("*.json"):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    documents.append(json.load(f))
            except Exception as e:
                print(f"Error reading {file_path}: {e}")
        
        return documents
    
    def query(self, collection: str, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        查询文档（基于简单条件过滤）
        
        Args:
            collection: 集合名称
            filters: 过滤条件
            
        Returns:
            匹配的文档列表
        """
        all_docs = self.list_all(collection)
        filtered_docs = []
        
        for doc in all_docs:
            match = True
            for key, value in filters.items():
                if key not in doc or doc[key] != value:
                    match = False
                    break
            
            if match:
                filtered_docs.append(doc)
        
        return filtered_docs
    
    def count(self, collection: str, filters: Optional[Dict[str, Any]] = None) -> int:
        """
        统计文档数量
        
        Args:
            collection: 集合名称
            filters: 可选的过滤条件
            
        Returns:
            文档数量
        """
        if filters:
            return len(self.query(collection, filters))
        return len(self.list_all(collection))

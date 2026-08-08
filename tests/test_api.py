"""
Test Suite - 数学推理数据资产管理工具测试集
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    """创建测试客户端"""
    with TestClient(app) as c:
        yield c


class TestHealthCheck:
    """健康检查测试"""
    
    def test_health_check(self, client):
        """测试健康检查端点"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "service" in data
        assert "version" in data


class TestProblemsAPI:
    """数学问题 API 测试"""
    
    def test_create_problem(self, client):
        """创建数学问题"""
        problem_data = {
            "content": "求解方程 x² + 2x - 3 = 0",
            "difficulty": "MEDIUM",
            "tags": ["代数", "二次方程"],
            "source": "人工整理"
        }
        
        response = client.post("/api/problems", json=problem_data)
        assert response.status_code == 201
        
        data = response.json()
        assert data["content"] == problem_data["content"]
        assert data["difficulty"] == "MEDIUM"
        assert "problem_id" in data
    
    def test_list_problems(self, client):
        """获取问题列表"""
        # 先创建一个问题
        self._create_test_problem(client)
        
        response = client.get("/api/problems")
        assert response.status_code == 200
        
        data = response.json()
        assert isinstance(data, list)
    
    def test_get_problem(self, client):
        """获取单个问题"""
        # 先创建一个问题
        problem_data = {
            "content": "证明勾股定理",
            "difficulty": "HARD",
            "tags": ["几何", "证明题"],
            "source": "开源数据集"
        }
        create_response = client.post("/api/problems", json=problem_data)
        problem_id = create_response.json()["problem_id"]
        
        # 获取问题详情
        response = client.get(f"/api/problems/{problem_id}")
        assert response.status_code == 200
        
        data = response.json()
        assert data["problem_id"] == problem_id
        assert data["content"] == problem_data["content"]
    
    def test_delete_problem(self, client):
        """删除问题"""
        # 先创建一个问题
        problem_data = {
            "content": "测试删除问题",
            "difficulty": "EASY",
            "tags": ["测试"],
            "source": "人工整理"
        }
        create_response = client.post("/api/problems", json=problem_data)
        problem_id = create_response.json()["problem_id"]
        
        # 删除问题
        delete_response = client.delete(f"/api/problems/{problem_id}")
        assert delete_response.status_code == 204
        
        # 验证已删除
        get_response = client.get(f"/api/problems/{problem_id}")
        assert get_response.status_code == 404
    
    def _create_test_problem(self, client, data=None):
        """辅助函数：创建测试问题"""
        if data is None:
            data = {
                "content": "测试问题内容",
                "difficulty": "MEDIUM",
                "tags": ["测试"],
                "source": "人工整理"
            }
        return client.post("/api/problems", json=data)


class TestConditionsAPI:
    """条件 API 测试"""
    
    def test_create_condition(self, client):
        """创建条件"""
        condition_data = {
            "problem_id": "test-problem-001",
            "content": "已知 a > 0",
            "condition_type": "basic"
        }
        
        response = client.post("/api/conditions", json=condition_data)
        assert response.status_code == 201
        
        data = response.json()
        assert data["content"] == condition_data["content"]
        assert "condition_id" in data
    
    def test_list_conditions(self, client):
        """获取条件列表"""
        response = client.get("/api/conditions")
        assert response.status_code == 200
        
        data = response.json()
        assert isinstance(data, list)


class TestSolutionsAPI:
    """解法 API 测试"""
    
    def test_create_solution(self, client):
        """创建解法"""
        solution_data = {
            "problem_id": "test-problem-001",
            "method_name": "公式法",
            "steps": [
                {"step_number": 1, "content": "确定系数"},
                {"step_number": 2, "content": "代入求根公式"}
            ],
            "is_optimal": True
        }
        
        response = client.post("/api/solutions", json=solution_data)
        assert response.status_code == 201
        
        data = response.json()
        assert data["method_name"] == "公式法"
        assert len(data["steps"]) == 2


class TestExperiencesAPI:
    """经验 API 测试"""
    
    def test_create_experience(self, client):
        """创建经验"""
        experience_data = {
            "type": "tip",
            "title": "二次方程解题技巧",
            "insight": "使用求根公式时注意判别式",
            "applications": ["一元二次方程", "抛物线顶点计算"],
            "tags": ["技巧", "代数"]
        }
        
        response = client.post("/api/experiences", json=experience_data)
        assert response.status_code == 201
        
        data = response.json()
        assert data["title"] == "二次方程解题技巧"
        assert data["type"] == "tip"


class TestDataValidation:
    """数据验证测试"""
    
    def test_invalid_difficulty(self, client):
        """测试无效的难度值"""
        problem_data = {
            "content": "测试无效难度",
            "difficulty": "VERY_HARD",  # 无效值
            "tags": ["测试"],
            "source": "人工整理"
        }
        
        response = client.post("/api/problems", json=problem_data)
        # Pydantic 会拒绝此请求
        assert response.status_code in [400, 422]
    
    def test_missing_required_fields(self, client):
        """测试缺失必填字段"""
        problem_data = {
            "content": "缺少必要字段"
            # 缺少 difficulty, source 等
        }
        
        response = client.post("/api/problems", json=problem_data)
        assert response.status_code in [400, 422]


class TestSchemaValidation:
    """JSON Schema 验证测试"""
    
    def test_valid_problem_structure(self, client):
        """测试有效的数据结构"""
        problem_data = {
            "content": "完整的测试题目",
            "difficulty": "MEDIUM",
            "tags": ["测试", "验证"],
            "source": "LLM 生成",
            "metadata": {"version": "1.0", "reviewed": True}
        }
        
        response = client.post("/api/problems", json=problem_data)
        assert response.status_code == 201


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])

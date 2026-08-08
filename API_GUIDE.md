# API 快速参考

## 数学问题管理

### 创建问题
```bash
curl -X POST "http://localhost:8000/api/problems" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "求解方程 x² + 2x - 3 = 0",
    "difficulty": "MEDIUM",
    "tags": ["代数", "二次方程"],
    "source": "人工整理"
  }'
```

### 列出所有问题
```bash
curl "http://localhost:8000/api/problems"
```

### 按难度筛选
```bash
curl "http://localhost:8000/api/problems?difficulty=HARD"
```

### 获取单个问题
```bash
curl "http://localhost:8000/api/problems/prob_YYYYMMDD_xxxxxx"
```

### 更新问题
```bash
curl -X PUT "http://localhost:8000/api/problems/{problem_id}" \
  -H "Content-Type: application/json" \
  -d '{
    "difficulty": "HARD",
    "metadata": {"reviewed": true}
  }'
```

### 删除问题
```bash
curl -X DELETE "http://localhost:8000/api/problems/{problem_id}"
```

## 条件管理

### 添加条件
```bash
curl -X POST "http://localhost:8000/api/conditions" \
  -H "Content-Type: application/json" \
  -d '{
    "problem_id": "prob_test_001",
    "content": "已知 a > 0",
    "condition_type": "basic"
  }'
```

### 按问题查询条件
```bash
curl "http://localhost:8000/api/conditions?problem_id=prob_test_001"
```

## 解法管理

### 添加入法
```bash
curl -X POST "http://localhost:8000/api/solutions" \
  -H "Content-Type: application/json" \
  -d '{
    "problem_id": "prob_test_001",
    "method_name": "公式法",
    "steps": [
      {"step_number": 1, "content": "确定系数"},
      {"step_number": 2, "content": "代入求根公式"}
    ],
    "is_optimal": false
  }'
```

## 经验管理

### 添加经验
```bash
curl -X POST "http://localhost:8000/api/experiences" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "tip",
    "title": "二次方程技巧",
    "insight": "判别式 Δ = b² - 4ac 决定根的个数",
    "applications": ["一元二次方程", "抛物线"],
    "tags": ["技巧", "代数"]
  }'
```

### 按类型查询经验
```bash
curl "http://localhost:8000/api/experiences?type=tip"
```

## 推理过程管理

### 添加推理
```bash
curl -X POST "http://localhost:8000/api/reasonings" \
  -H "Content-Type: application/json" \
  -d '{
    "solution_id": "sol_test_001",
    "step_number": 1,
    "content": "计算判别式 Δ",
    "reasoning_type": "deductive",
    "confidence": 1.0
  }'
```

## 性质管理

### 添加性质
```bash
curl -X POST "http://localhost:8000/api/properties" \
  -H "Content-Type: application/json" \
  -d '{
    "condition_id": "cond_test_001",
    "content": "正数开平方有实数解",
    "property_type": "logical"
  }'
```

## 健康检查

```bash
curl "http://localhost:8000/health"
```

返回：
```json
{
  "status": "healthy",
  "service": "Math Dataset Pipeline",
  "version": "0.1.0"
}
```

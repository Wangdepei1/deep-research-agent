"""
工具层：为 Agent 提供外部能力
当前为模拟实现，可无缝替换为真实 API（Serper/Exa/Tavily 等）
"""
import random
from typing import List, Dict


class SearchTool:
    """搜索工具：模拟多源信息检索"""

    MOCK_KNOWLEDGE_BASE = {
        "新能源电池": [
            {"source": "宁德时代财报 2025", "content": "宁德时代麒麟电池量产，能量密度 255Wh/kg", "date": "2025-03"},
            {"source": "比亚迪技术发布会", "content": "刀片电池第二代成本下降 15%，安全性通过针刺测试", "date": "2025-06"},
            {"source": "Nature Energy", "content": "固态电池实验室阶段能量密度突破 400Wh/kg，预计 2028 年商用", "date": "2025-01"},
        ],
        "人工智能芯片": [
            {"source": "NVIDIA GTC 2026", "content": "Blackwell Ultra 架构 FP4 算力提升 2.5 倍", "date": "2026-03"},
            {"source": "华为昇腾生态大会", "content": "昇腾 910C 集群算力密度对标 H100，互联带宽提升 30%", "date": "2026-02"},
            {"source": "小米 AI 发布会", "content": "MiMo-V2.5-Pro 在代码生成评测中位列开源模型第一", "date": "2026-04"},
        ],
        "default": [
            {"source": "行业研究报告", "content": "该领域 2026 年市场规模预计增长 25%", "date": "2026-04"},
            {"source": "技术博客", "content": "头部玩家正在从单一模型向多 Agent 架构转型", "date": "2026-03"},
        ]
    }

    def search(self, query: str, top_k: int = 3) -> List[Dict]:
        """模拟语义搜索"""
        for keyword, results in self.MOCK_KNOWLEDGE_BASE.items():
            if keyword in query:
                return results[:top_k]
        return self.MOCK_KNOWLEDGE_BASE["default"][:top_k]


class CalculatorTool:
    """计算工具：执行数值运算与简单数据分析"""

    def calculate(self, expression: str) -> str:
        """安全计算（仅支持简单表达式）"""
        try:
            # 白名单过滤，防止代码注入
            allowed = set("0123456789+-*/(). ")
            if not all(c in allowed for c in expression):
                return "错误：表达式包含非法字符"
            result = eval(expression)
            return f"计算结果: {result}"
        except Exception as e:
            return f"计算失败: {str(e)}"


class ToolRegistry:
    """工具注册中心"""
    def __init__(self):
        self.search = SearchTool()
        self.calculator = CalculatorTool()

    def get_tool_description(self) -> str:
        return """
可用工具:
1. search(query: str) -> 执行网络搜索，返回相关文献/新闻/数据
2. calculate(expression: str) -> 执行数学计算，如 "(100+200)*3"
"""

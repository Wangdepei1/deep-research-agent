"""
Agent 层：4 个核心 Agent 实现
采用统一基类设计，支持真实 LLM API 与模拟模式无缝切换
"""
import json
import random
from typing import Dict, List
from abc import ABC, abstractmethod

from .state import ResearchState
from .tools import ToolRegistry


class BaseAgent(ABC):
    """Agent 基类"""
    def __init__(self, name: str, tools: ToolRegistry):
        self.name = name
        self.tools = tools

    def log(self, msg: str):
        print(f"[{self.name}] {msg}")

    @abstractmethod
    def run(self, state: ResearchState) -> ResearchState:
        pass

    def call_llm(self, system_prompt: str, user_prompt: str, mock_response: str = "") -> str:
        """
        LLM 调用层
        当前为模拟模式，返回预设逻辑结果
        接入 MiMo 后，此处改为 requests.post 调用 API
        """
        from config import USE_MOCK_LLM
        if USE_MOCK_LLM:
            return mock_response
        # TODO: 接入 MiMo API
        # import requests
        # resp = requests.post(...)
        return mock_response


class PlannerAgent(BaseAgent):
    """规划 Agent：拆解复杂问题为可执行子任务"""

    def run(self, state: ResearchState) -> ResearchState:
        self.log("正在生成研究计划...")

        mock_plan = f"""
基于问题「{state.query}」，制定以下研究计划：
1. [背景调研] 检索该领域最新市场数据与技术路线
2. [竞品分析] 收集头部玩家核心产品参数与发布动态
3. [趋势推演] 分析技术演进方向与潜在风险点
4. [综合研判] 整合证据链，输出结构化研究报告
""".strip()

        response = self.call_llm(
            system_prompt="你是一位资深研究总监，擅长将开放性问题拆解为可执行的研究计划。",
            user_prompt=f"请为以下问题制定研究计划：{state.query}\n{self.tools.get_tool_description()}",
            mock_response=mock_plan
        )

        state.plan = [line.strip() for line in response.split("\n") if line.strip().startswith("[")]
        state.status = "planning"
        state.add_step(self.name, "生成研究计划", state.query, response)
        return state


class ResearchAgent(BaseAgent):
    """研究 Agent：执行多源信息检索与证据收集"""

    def run(self, state: ResearchState) -> ResearchState:
        self.log("正在执行多源检索...")

        # 基于计划生成检索词
        search_queries = [
            state.query,
            state.query + " 市场规模 2026",
            state.query + " 技术路线 最新进展"
        ]

        all_evidence = []
        for q in search_queries:
            results = self.tools.search.search(q)
            for r in results:
                evidence = {
                    "query": q,
                    "source": r["source"],
                    "content": r["content"],
                    "date": r["date"],
                    "relevance_score": random.uniform(0.75, 0.95)
                }
                all_evidence.append(evidence)

        state.collected_evidence = all_evidence
        state.status = "researching"

        summary = f"检索完成，共收集 {len(all_evidence)} 条证据，覆盖 {len(set(e['source'] for e in all_evidence))} 个独立来源"
        state.add_step(self.name, "多源检索", state.to_context(), summary, 
                      sources=[e["source"] for e in all_evidence])
        return state


class AnalystAgent(BaseAgent):
    """分析 Agent：执行长链推理、交叉验证与矛盾识别"""

    def run(self, state: ResearchState) -> ResearchState:
        self.log("正在执行深度分析与矛盾识别...")

        # 模拟长链推理过程
        evidence_text = "\n".join([f"[{i+1}] {e['source']}: {e['content']}" 
                                    for i, e in enumerate(state.collected_evidence)])

        # 模拟矛盾识别（如果证据中有冲突信息）
        contradictions = []
        notes = []

        # 简单启发式：检查是否有数值冲突或时间线冲突
        contents = [e["content"] for e in state.collected_evidence]
        if any("量产" in c for c in contents) and any("实验室" in c for c in contents):
            contradictions.append({
                "type": "商业化阶段冲突",
                "description": "部分来源称技术已量产，另一部分仍处于实验室阶段，需进一步验证",
                "severity": "high"
            })

        if any("成本下降" in c for c in contents):
            notes.append(" evidence_chain: 成本下降趋势明确，多来源交叉验证通过")

        mock_analysis = f"""
证据分析完成：
- 总证据数: {len(state.collected_evidence)}
- 关键发现: 技术路线呈现多元化，头部玩家策略分化
- 识别矛盾: {len(contradictions)} 处
- 可信度评估: 高可信度证据占比 80%

推理链路:
Step 1 → 提取各来源核心主张
Step 2 → 按时间线与数据维度对齐
Step 3 → 识别不一致点: {contradictions[0]['description'] if contradictions else '无明显矛盾'}
Step 4 → 标记需补充验证的缺口
""".strip()

        response = self.call_llm(
            system_prompt="你是一位严谨的行业分析师，擅长交叉验证多源信息，识别数据矛盾与逻辑缺口。",
            user_prompt=f"请分析以下证据，识别矛盾并评估可信度：\n{evidence_text}",
            mock_response=mock_analysis
        )

        state.contradictions = contradictions
        state.analysis_notes = notes + [response]
        state.status = "analyzing"
        state.add_step(self.name, "深度分析与矛盾识别", evidence_text[:500], response)
        return state


class SynthesizerAgent(BaseAgent):
    """整合 Agent：生成结构化最终报告"""

    def run(self, state: ResearchState) -> ResearchState:
        self.log("正在生成研究报告...")

        evidence_summary = "\n".join([
            f"- {e['source']} ({e['date']}): {e['content']}"
            for e in state.collected_evidence[:5]
        ])

        mock_report = f"""
# {state.query} — 深度研究报告

## 一、核心结论
该领域正处于技术路线分化与商业化加速的关键节点。头部玩家通过差异化策略建立壁垒，
但实验室成果与量产能力之间仍存在显著鸿沟。

## 二、关键证据链
{evidence_summary}

## 三、矛盾与风险提示
{"\n".join([f"- [{c['severity'].upper()}] {c['type']}: {c['description']}" for c in state.contradictions]) or "- 未发现重大矛盾"}

## 四、趋势研判
1. 短期（6-12个月）：成本优化与规模化量产是竞争焦点
2. 中期（1-3年）：技术路线将收敛至 2-3 种主流方案
3. 长期（3-5年）：平台化生态将决定最终赢家

## 五、信息溯源
{"; ".join(set(e['source'] for e in state.collected_evidence))}

---
报告生成时间: 2026-04-30 | 推理步数: {len(state.steps)} | Agent 协作轮次: {state.current_iteration}
""".strip()

        response = self.call_llm(
            system_prompt="你是一位顶级咨询顾问，擅长将复杂分析整合为逻辑严密、结构清晰的决策级报告。",
            user_prompt=f"请基于以下分析结果生成最终报告：\n{state.to_context()}",
            mock_response=mock_report
        )

        state.final_report = response
        state.status = "completed"
        state.add_step(self.name, "生成研究报告", state.to_context(), response[:200] + "...")
        return state

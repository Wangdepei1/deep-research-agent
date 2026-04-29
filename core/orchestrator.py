"""
编排器：多 Agent 协作调度中心
支持长链推理的递归调用、状态持久化与迭代控制
"""
from .state import ResearchState
from .tools import ToolRegistry
from .agents import PlannerAgent, ResearchAgent, AnalystAgent, SynthesizerAgent
from config import MAX_ITERATIONS


class ResearchOrchestrator:
    """
    研究任务编排器
    核心逻辑流: Planner → Researcher → Analyst → [递归验证] → Synthesizer
    """
    def __init__(self):
        self.tools = ToolRegistry()
        self.planner = PlannerAgent("Planner", self.tools)
        self.researcher = ResearchAgent("Researcher", self.tools)
        self.analyst = AnalystAgent("Analyst", self.tools)
        self.synthesizer = SynthesizerAgent("Synthesizer", self.tools)

    def run(self, query: str) -> ResearchState:
        """执行完整研究流程"""
        state = ResearchState(query=query)

        # Phase 1: 规划
        state = self.planner.run(state)

        # Phase 2: 研究（支持多轮递归）
        state = self.researcher.run(state)

        # Phase 3: 分析（长链推理核心）
        state = self.analyst.run(state)

        # Phase 4: 矛盾驱动的递归验证（若发现高优先级矛盾，补充研究）
        while state.contradictions and state.current_iteration < MAX_ITERATIONS:
            state.current_iteration += 1
            # 基于矛盾生成补充检索词
            for contra in state.contradictions:
                if contra.get("severity") == "high":
                    additional = self.tools.search.search(
                        query + " " + contra["type"] + " 验证"
                    )
                    state.collected_evidence.extend([
                        {"query": "补充验证", "source": r["source"], 
                         "content": r["content"], "date": r["date"],
                         "relevance_score": 0.9} for r in additional
                    ])
            # 重新分析
            state = self.analyst.run(state)

        # Phase 5: 整合输出
        state = self.synthesizer.run(state)

        return state

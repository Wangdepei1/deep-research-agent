"""
全局状态管理
支持长链推理中的状态持久化与跨 Agent 上下文传递
"""
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class ResearchStep:
    """单步推理记录"""
    agent_name: str
    action: str
    input_data: str
    output_data: str
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    sources: List[str] = field(default_factory=list)


@dataclass
class ResearchState:
    """研究任务全局状态"""
    query: str
    plan: List[str] = field(default_factory=list)
    collected_evidence: List[Dict[str, Any]] = field(default_factory=list)
    analysis_notes: List[str] = field(default_factory=list)
    contradictions: List[Dict[str, Any]] = field(default_factory=list)
    final_report: str = ""
    steps: List[ResearchStep] = field(default_factory=list)
    current_iteration: int = 0
    status: str = "pending"  # pending / planning / researching / analyzing / synthesizing / completed

    def add_step(self, agent_name: str, action: str, input_data: str, output_data: str, sources=None):
        self.steps.append(ResearchStep(
            agent_name=agent_name,
            action=action,
            input_data=input_data,
            output_data=output_data,
            sources=sources or []
        ))

    def to_context(self) -> str:
        """将当前状态转为上下文字符串，供 Agent 消费"""
        ctx = f"原始问题: {self.query}\n"
        ctx += f"执行计划: {' -> '.join(self.plan)}\n"
        ctx += f"已收集证据: {len(self.collected_evidence)} 条\n"
        ctx += f"发现矛盾: {len(self.contradictions)} 处\n"
        if self.analysis_notes:
            ctx += "分析笔记:\n" + "\n".join(f"- {n}" for n in self.analysis_notes[-3:]) + "\n"
        return ctx

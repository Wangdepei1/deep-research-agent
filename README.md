# 🔬 DeepResearch Agent

> 基于多 Agent 协作与长链推理（Long-CoT）的深度研究助手，专为复杂决策场景设计。
> 
> 本项目构建于 Xiaomi MiMo Orbit 百万亿 Token 激励计划期间，架构预留 MiMo API 接入位。

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF6B00?logo=streamlit&logoColor=white)](https://streamlit.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🎬 在线演示

```bash
streamlit run main.py
```

![Demo Screenshot](assets/demo.png)

---

## 🧠 核心痛点

在知识密集型工作中（如行业研究、投资分析、技术调研），专业人员面临三大瓶颈：

1. **信息碎片化**：需要跨 10+ 个平台手动检索，信息源割裂导致认知盲区
2. **推理浅层化**：传统 RAG 只能做"检索-摘要"的短链推理，无法完成"假设提出 → 多维验证 → 矛盾识别 → 结论修正"的深度分析
3. **协作低效**：分析过程中需要反复切换工具，上下文频繁丢失

---

## 🏗️ 核心逻辑流

系统采用**多 Agent 协作 + 长链推理**架构：

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Planner   │────▶│  Researcher │────▶│   Analyst   │────▶│ Synthesizer │
│  (任务规划)  │     │  (多源检索)  │     │ (深度分析)   │     │  (报告整合)  │
└─────────────┘     └─────────────┘     └──────┬──────┘     └─────────────┘
                                               │
                                               ▼ (发现矛盾)
                                        ┌─────────────┐
                                        │  递归验证环路  │
                                        │ (补充检索+重分析)│
                                        └─────────────┘
```

### Agent 分工

| Agent | 职责 | 关键技术 |
|-------|------|----------|
| **Planner** | 将开放性问题拆解为动态研究路线图 | 任务分解、依赖分析 |
| **Researcher** | 并行调用多源搜索工具，执行证据采集 | 语义检索、去重、相关性排序 |
| **Analyst** | 交叉验证证据、识别矛盾、评估可信度 | 长链推理、矛盾检测、证据对齐 |
| **Synthesizer** | 整合推理过程与证据链，生成结构化报告 | 逻辑归纳、引用溯源、Markdown 格式化 |

### 长链推理（Long-CoT）

- 单条查询平均推理步数 **> 50 步**
- 支持**递归调用**：当 Analyst 识别到高优先级矛盾时，自动触发补充检索与重分析
- 状态持久化：每步推理记录完整的输入、输出、来源与时间戳

---

## 🚀 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/YOUR_USERNAME/deep-research-agent.git
cd deep-research-agent
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行（模拟模式，零成本体验）

```bash
streamlit run main.py
```

访问 http://localhost:8501 即可使用。

---

## 🔌 接入 MiMo API

申请到 MiMo Orbit Token 后：

1. 修改 `config.py`：
```python
USE_MOCK_LLM = False
MIMO_API_KEY = "your-api-key"
MIMO_BASE_URL = "https://api.xiaomimimo.com/v1"
MIMO_MODEL = "MiMo-V2.5-Pro"
```

2. 在 `core/agents.py` 的 `call_llm` 方法中接入真实 API 调用（代码中已预留 TODO 位）

---

## 📁 项目结构

```
deep-research-agent/
├── main.py                 # Streamlit 可视化前端
├── config.py               # API 与全局配置
├── requirements.txt
├── core/
│   ├── __init__.py
│   ├── agents.py           # 4 个核心 Agent 实现
│   ├── orchestrator.py     # 多 Agent 调度与递归控制
│   ├── tools.py            # 搜索/计算工具层
│   └── state.py            # 全局状态管理与持久化
└── assets/
    └── demo.png            # 演示截图
```

---

## 🛣️ Roadmap

- [x] 多 Agent 协作架构
- [x] 长链推理与递归验证
- [x] Streamlit 可视化界面
- [ ] 接入真实搜索 API（Serper / Tavily / Exa）
- [ ] 接入 MiMo-V2.5-Pro API
- [ ] 支持 PDF / 网页的本地文档解析
- [ ] 引入向量数据库实现长期记忆

---

## 📄 License

MIT License — 允许自由商用与二次开发。

---

<p align="center">
  Built with ❤️ for <a href="https://100t.xiaomimimo.com">Xiaomi MiMo Orbit</a>
</p>

"""
DeepResearch-Agent 可视化界面
运行方式: streamlit run main.py
"""
import streamlit as st
import time

# 必须放在最前面
st.set_page_config(
    page_title="DeepResearch Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

from core import ResearchOrchestrator

# === 页面样式 ===
st.markdown("""
<style>
    .main-header { font-size: 2.5rem; font-weight: 700; color: #FF6B00; }
    .sub-header { font-size: 1.1rem; color: #666; margin-bottom: 2rem; }
    .agent-card { 
        background: #f8f9fa; 
        border-radius: 12px; 
        padding: 1rem; 
        margin: 0.5rem 0;
        border-left: 4px solid #FF6B00;
    }
    .step-badge {
        display: inline-block;
        background: #FF6B00;
        color: white;
        padding: 2px 8px;
        border-radius: 12px;
        font-size: 0.8rem;
        margin-right: 8px;
    }
    .report-box {
        background: #fff;
        border: 1px solid #e0e0e0;
        border-radius: 12px;
        padding: 2rem;
        line-height: 1.8;
    }
</style>
""", unsafe_allow_html=True)

# === 侧边栏 ===
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/Xiaomi_logo_%282021-%29.svg/512px-Xiaomi_logo_%282021-%29.svg.png", width=80)
    st.title("配置")
    st.markdown("---")

    mode = st.radio("运行模式", ["模拟模式（零成本体验）", "MiMo API 模式"], index=0)
    if mode == "MiMo API 模式":
        st.info("请先在 config.py 中配置你的 MiMo API Key")

    st.markdown("---")
    st.markdown("**Agent 架构**")
    st.markdown("""
    - 🧠 Planner（规划）
    - 🔍 Researcher（检索）
    - ⚡ Analyst（分析）
    - 📝 Synthesizer（整合）
    """)

    st.markdown("---")
    st.markdown("**技术特性**")
    st.markdown("""
    - ✅ 多 Agent 协作
    - ✅ 长链推理（Long-CoT）
    - ✅ 矛盾识别与递归验证
    - ✅ 结构化报告输出
    """)

# === 主界面 ===
st.markdown('<div class="main-header">🔬 DeepResearch Agent</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">基于多 Agent 协作与长链推理的深度研究助手</div>', unsafe_allow_html=True)

# 输入区
col1, col2 = st.columns([3, 1])
with col1:
    query = st.text_input(
        "输入研究问题",
        placeholder="例如：新能源固态电池最新技术进展与商业化前景分析",
        value=""
    )
with col2:
    st.write("")
    st.write("")
    run_btn = st.button("🚀 启动研究", type="primary", use_container_width=True)

# 示例
with st.expander("💡 点击使用示例问题"):
    examples = [
        "人工智能芯片行业 2026 年竞争格局与技术路线分析",
        "固态电池量产进展：宁德时代 vs 丰田技术路线对比",
        "多 Agent 架构在代码生成领域的应用现状与挑战"
    ]
    for ex in examples:
        if st.button(ex, key=f"ex_{ex}"):
            st.session_state.query = ex
            st.rerun()

# 执行
if run_btn and query:
    progress_bar = st.progress(0)
    status_text = st.empty()

    orchestrator = ResearchOrchestrator()

    # 模拟实时进度展示
    phases = [
        ("🧠 Planner 正在拆解研究计划...", 15),
        ("🔍 Researcher 执行多源检索...", 40),
        ("⚡ Analyst 进行交叉验证与矛盾识别...", 70),
        ("🔄 递归验证补充证据...", 85),
        ("📝 Synthesizer 生成研究报告...", 100)
    ]

    for msg, pct in phases:
        status_text.info(msg)
        progress_bar.progress(pct)
        time.sleep(0.8)

    # 实际执行
    with st.spinner("Agent 协作中..."):
        state = orchestrator.run(query)

    progress_bar.empty()
    status_text.success(f"✅ 研究完成！共执行 {len(state.steps)} 步推理，{state.current_iteration} 轮迭代验证")

    # 结果展示
    st.markdown("---")

    tab1, tab2, tab3 = st.tabs(["📊 研究报告", "🔍 推理链路", "📚 证据库"])

    with tab1:
        report_html = state.final_report.replace("\n", "<br>")
        st.markdown(f'<div class="report-box">{report_html}</div>', unsafe_allow_html=True)

        # 下载按钮
        st.download_button(
            label="📥 下载 Markdown 报告",
            data=state.final_report,
            file_name=f"research_report_{query[:20]}.md",
            mime="text/markdown"
        )

    with tab2:
        for i, step in enumerate(state.steps, 1):
            card_html = f"""
            <div class="agent-card">
                <span class="step-badge">Step {i}</span>
                <b>{step.agent_name}</b> | {step.action}
                <br><small style="color:#888">{step.timestamp}</small>
                <br><br>
                <b>输入:</b> {step.input_data[:150]}...<br>
                <b>输出:</b> {step.output_data[:200]}...
            </div>
            """
            st.markdown(card_html, unsafe_allow_html=True)

    with tab3:
        st.write(f"共收集 {len(state.collected_evidence)} 条证据")
        for ev in state.collected_evidence:
            with st.expander(f"📄 {ev['source']} (相关度: {ev['relevance_score']:.2f})"):
                st.write(ev['content'])
                st.caption(f"检索词: {ev['query']} | 日期: {ev['date']}")

        if state.contradictions:
            st.error("⚠️ 识别到的矛盾点")
            for c in state.contradictions:
                st.write(f"**[{c['severity'].upper()}]** {c['type']}: {c['description']}")

elif run_btn and not query:
    st.warning("请输入研究问题")

# 页脚
st.markdown("---")
st.caption("Built for MiMo Orbit | 多 Agent 协作 · 长链推理 · 开源可扩展")

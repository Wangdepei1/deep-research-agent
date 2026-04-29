"""
API 配置中心
默认使用模拟模式（无需 API Key 即可体验完整流程）
申请到 MiMo Token 后，取消注释下方配置并填入你的 Key
"""
import os
from dotenv import load_dotenv

load_dotenv()

# === MiMo API 配置（申请到 Token 后启用）===
# MIMO_API_KEY = os.getenv("MIMO_API_KEY", "your-mimo-api-key")
# MIMO_BASE_URL = "https://api.xiaomimimo.com/v1"  # 示例地址，以官方为准
# MIMO_MODEL = "MiMo-V2.5-Pro"

# === 备用：OpenAI 格式兼容配置 ===
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
# OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
# OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")

# === 当前模式 ===
USE_MOCK_LLM = True  # True=模拟模式（零成本演示）; False=真实 API 模式
MAX_ITERATIONS = 5   # 单任务最大 Agent 迭代次数

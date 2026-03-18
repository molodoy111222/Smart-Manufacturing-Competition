import random
from datetime import datetime
from pathlib import Path

import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="机器人研究智能体",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================
# 解决 matplotlib 中文显示问题
# =========================
def setup_chinese_font():
    candidate_paths = [
        r"C:\Windows\Fonts\msyh.ttc",      # Microsoft YaHei
        r"C:\Windows\Fonts\msyhbd.ttc",
        r"C:\Windows\Fonts\simhei.ttf",    # SimHei
        r"C:\Windows\Fonts\simsun.ttc",    # SimSun
    ]

    font_found = False
    for font_path in candidate_paths:
        if Path(font_path).exists():
            fm.fontManager.addfont(font_path)
            font_prop = fm.FontProperties(fname=font_path)
            plt.rcParams["font.family"] = font_prop.get_name()
            font_found = True
            break

    if not font_found:
        plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "SimSun", "DejaVu Sans"]

    plt.rcParams["axes.unicode_minus"] = False


setup_chinese_font()


# =========================
# 数据与状态初始化
# =========================
if "page" not in st.session_state:
    st.session_state.page = "home"

if "history_questions" not in st.session_state:
    st.session_state.history_questions = [
        "请帮我分析一篇机器人抓取论文的创新点",
        "如何设计一个机械臂路径规划仿真方案",
        "帮我整理论文相关工作部分的结构",
        "机器人控制中的鲁棒性怎么评价",
        "请比较强化学习和传统控制在移动机器人中的优缺点",
    ]

if "chat_history" not in st.session_state:
    st.session_state.chat_history = {
        "论文阅读与评价": [
            {
                "role": "assistant",
                "content": "欢迎来到论文阅读与评价模块。你可以上传论文摘要、粘贴段落，或让我帮你分析创新性、方法、实验与不足。"
            }
        ],
        "仿真设计": [
            {
                "role": "assistant",
                "content": "欢迎来到仿真设计模块。你可以告诉我机器人类型、任务场景、控制方法，我会帮你设计仿真方案。"
            }
        ],
        "论文撰写": [
            {
                "role": "assistant",
                "content": "欢迎来到论文撰写模块。你可以让我帮你生成摘要、引言、方法、实验设计与润色内容。"
            }
        ],
    }


# =========================
# 页面样式
# =========================
st.markdown(
    """
    <style>
        .main {
            background: linear-gradient(180deg, #f7f9fc 0%, #eef3fb 100%);
        }
        .hero-box {
            background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 55%, #38bdf8 100%);
            padding: 2.2rem 2rem 1.8rem 2rem;
            border-radius: 24px;
            color: white;
            box-shadow: 0 10px 30px rgba(15, 23, 42, 0.18);
            margin-bottom: 1.2rem;
        }
        .hero-title {
            font-size: 2.4rem;
            font-weight: 800;
            margin-bottom: 0.4rem;
        }
        .hero-subtitle {
            font-size: 1.02rem;
            opacity: 0.95;
            line-height: 1.7;
        }
        .module-card {
            background: rgba(255,255,255,0.92);
            border-radius: 22px;
            padding: 1.2rem 1.1rem 1rem 1.1rem;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
            min-height: 230px;
            border: 1px solid rgba(148, 163, 184, 0.18);
        }
        .module-title {
            font-size: 1.2rem;
            font-weight: 800;
            color: #0f172a;
            margin-bottom: 0.35rem;
        }
        .module-desc {
            color: #475569;
            font-size: 0.95rem;
            line-height: 1.7;
            min-height: 92px;
        }
        .small-badge {
            display: inline-block;
            padding: 0.28rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            color: #1e3a8a;
            background: #dbeafe;
            margin-bottom: 0.85rem;
        }
        .section-title {
            font-size: 1.35rem;
            font-weight: 800;
            color: #0f172a;
            margin: 0.4rem 0 0.7rem 0;
        }
        .info-card {
            background: white;
            border-radius: 20px;
            padding: 1rem 1.1rem;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
            border: 1px solid rgba(148, 163, 184, 0.16);
        }
        .metric-card {
            background: linear-gradient(135deg, #ffffff 0%, #f8fbff 100%);
            border-radius: 18px;
            padding: 0.9rem 1rem;
            border: 1px solid rgba(148, 163, 184, 0.18);
            box-shadow: 0 6px 18px rgba(15, 23, 42, 0.05);
        }
        .footer-note {
            color: #64748b;
            font-size: 0.9rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================
# 工具函数
# =========================
def set_page(page_name: str):
    st.session_state.page = page_name


def record_question(question: str):
    if question and question.strip():
        st.session_state.history_questions.append(question.strip())


def estimate_profile_from_history(history_questions):
    text = " ".join(history_questions)

    dimensions = {
        "文献理解": 65,
        "系统思维": 60,
        "工程实现": 55,
        "科研表达": 58,
        "创新意识": 57,
        "问题聚焦": 62,
    }

    keyword_map = {
        "文献理解": ["论文", "摘要", "创新", "评价", "相关工作", "实验", "方法", "阅读"],
        "系统思维": ["系统", "框架", "整体", "模块", "架构", "流程"],
        "工程实现": ["仿真", "机械臂", "控制", "路径规划", "部署", "代码", "传感器"],
        "科研表达": ["写作", "润色", "引言", "摘要", "论文撰写", "英文", "表达"],
        "创新意识": ["创新", "改进", "新方法", "对比", "突破", "优化"],
        "问题聚焦": ["如何", "怎么", "请帮我", "比较", "评价", "设计"],
    }

    for dim, kws in keyword_map.items():
        hit = sum(text.count(k) for k in kws)
        dimensions[dim] += min(hit * 4, 22)

    diversity_bonus = min(len(history_questions) * 2, 10)
    for key in dimensions:
        dimensions[key] = min(dimensions[key] + diversity_bonus, 95)

    return dimensions


def draw_radar_chart(scores: dict):
    labels = list(scores.keys())
    values = list(scores.values())

    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
    values += values[:1]
    angles += angles[:1]

    # 图整体缩小一点
    fig, ax = plt.subplots(figsize=(4.2, 3.8), subplot_kw=dict(polar=True))
    fig.patch.set_facecolor("white")

    ax.plot(angles, values, linewidth=2.4)
    ax.fill(angles, values, alpha=0.20)

    # 分类文字往外移一点，避免和图挤在一起
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels, fontsize=11)
    ax.tick_params(axis="x", pad=18)

    # 数值刻度稍微小一点
    ax.set_yticks([20, 40, 60, 80, 100])
    ax.set_yticklabels(["20", "40", "60", "80", "100"], fontsize=9)

    ax.set_ylim(0, 100)

    # 标题和图拉开距离
    ax.set_title("用户科研能力画像雷达图", pad=22, fontsize=15, fontweight="bold")

    ax.grid(alpha=0.55)

    # 自动留白，防止标题和外圈文字重叠
    plt.tight_layout(pad=1.2)

    return fig


def fake_agent_response(module_name: str, prompt: str) -> str:
    prompt_lower = prompt.lower()

    if module_name == "论文阅读与评价":
        return f"""
### 论文阅读与评价结果
**你的问题：** {prompt}

我建议从以下几个维度展开：
1. **研究问题是否明确**：论文要解决的机器人研究痛点是什么。
2. **方法是否有创新**：与已有方法相比，模型、控制策略或实验流程有什么不同。
3. **实验是否充分**：是否有消融实验、对比实验、真实场景验证。
4. **局限性是否清晰**：例如泛化性、实时性、样本效率、硬件依赖。

**快速评价模板：**
- 创新性：中上
- 技术完整度：较高
- 实验说服力：视对比基线而定
- 可复现性：建议关注数据、超参数与硬件说明

你也可以继续把摘要或某一段方法部分发给我，我可以逐段帮你分析。
"""

    if module_name == "仿真设计":
        return f"""
### 仿真设计建议
**你的需求：** {prompt}

建议采用以下设计路径：
1. **任务定义**：明确机器人类型、动作目标、评价指标。
2. **平台选择**：Gazebo、PyBullet、Webots、Isaac Sim 可按精度与开发成本选择。
3. **环境建模**：包括障碍物、传感器噪声、动力学约束。
4. **控制与算法**：轨迹规划、强化学习、视觉伺服或经典控制。
5. **结果评估**：成功率、耗时、稳定性、路径长度、能耗等。

**推荐输出物：**
- 系统框图
- 仿真流程图
- 参数表
- 对比实验表

如果你告诉我具体是机械臂、移动机器人还是人形机器人，我可以继续细化到实验配置级别。
"""

    return f"""
### 论文撰写建议
**你的任务：** {prompt}

你可以按下面结构推进：
1. **摘要**：研究背景、方法、结果、贡献。
2. **引言**：问题定义、研究意义、现有不足、本文贡献。
3. **方法**：系统架构、算法细节、公式推导、实现流程。
4. **实验**：平台、数据集、评价指标、对比基线、消融实验。
5. **结论**：总结贡献、指出局限、展望未来研究方向。

**写作提醒：**
- 用“问题—方法—结果—价值”结构组织语言。
- 图表标题尽量信息化。
- 贡献点建议控制在 3 条左右，并且彼此独立。

如果你愿意，我建议下一步直接写某一部分，比如“引言”或“方法”。
"""


def module_page(module_name: str, description: str, suggestions: list[str]):
    st.button("← 返回主界面", on_click=set_page, args=("home",))

    st.markdown(
        f"""
        <div class="hero-box">
            <div class="hero-title">{module_name}</div>
            <div class="hero-subtitle">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([2.1, 1], gap="large")

    with left:
        chat_key = module_name
        for msg in st.session_state.chat_history[chat_key]:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        user_prompt = st.chat_input(f"请输入你在“{module_name}”中的需求")
        if user_prompt:
            st.session_state.chat_history[chat_key].append({"role": "user", "content": user_prompt})
            record_question(user_prompt)

            with st.chat_message("user"):
                st.markdown(user_prompt)

            response = fake_agent_response(module_name, user_prompt)
            with st.chat_message("assistant"):
                st.markdown(response)

            st.session_state.chat_history[chat_key].append({"role": "assistant", "content": response})
            st.rerun()

    with right:
        st.markdown('<div class="section-title">智能体辅助面板</div>', unsafe_allow_html=True)
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.markdown("**推荐操作**")
        for idx, item in enumerate(suggestions, start=1):
            st.markdown(f"{idx}. {item}")

        st.divider()
        st.markdown("**快捷输入示例**")
        sample_prompts = {
            "论文阅读与评价": [
                "帮我评价这篇机器人抓取论文的创新性",
                "请总结该论文方法部分的核心逻辑",
                "这篇论文的实验设计有哪些不足？",
            ],
            "仿真设计": [
                "帮我设计一个移动机器人避障仿真实验",
                "机械臂抓取任务适合用什么仿真平台？",
                "请给出仿真指标与对比实验方案",
            ],
            "论文撰写": [
                "帮我写一个机器人路径规划论文摘要",
                "请润色我的引言第一段",
                "给我一个实验部分的写作模板",
            ],
        }
        for sample in sample_prompts[module_name]:
            st.code(sample, language="text")
        st.markdown("</div>", unsafe_allow_html=True)


# =========================
# 侧边栏
# =========================
with st.sidebar:
    st.title("🤖 机器人研究智能体")
    st.caption("面向机器人科研场景的智能分析与辅助写作平台")

    st.markdown("---")
    st.subheader("导航")
    if st.button("🏠 主界面", width="stretch"):
        set_page("home")
    if st.button("📘 论文阅读与评价", width="stretch"):
        set_page("论文阅读与评价")
    if st.button("🧪 仿真设计", width="stretch"):
        set_page("仿真设计")
    if st.button("✍️ 论文撰写", width="stretch"):
        set_page("论文撰写")

    st.markdown("---")
    st.subheader("使用概况")
    st.metric("累计提问数", len(st.session_state.history_questions))
    st.metric("最近访问", datetime.now().strftime("%Y-%m-%d"))

    if st.button("清空历史提问", width="stretch"):
        st.session_state.history_questions = []
        st.success("历史提问已清空")


# =========================
# 主界面
# =========================
if st.session_state.page == "home":
    st.markdown(
        """
        <div class="hero-box">
            <div class="hero-title">机器人研究智能体</div>
            <div class="hero-subtitle">
                聚焦机器人科研流程，为你提供论文阅读与评价、仿真设计、论文撰写三大核心能力。<br>
                你可以从任意模块进入，与智能体进行多轮交互，并在主界面查看基于历史提问生成的科研能力画像。
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-title">核心功能模块</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3, gap="large")

    with col1:
        st.markdown(
            """
            <div class="module-card">
                <div class="small-badge">Paper Review</div>
                <div class="module-title">论文阅读与评价</div>
                <div class="module-desc">
                    支持对机器人领域论文进行结构化阅读、创新点评价、实验设计分析与不足总结，帮助使用者快速建立文献理解框架。
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("进入论文阅读与评价", key="go_paper", width="stretch"):
            set_page("论文阅读与评价")

    with col2:
        st.markdown(
            """
            <div class="module-card">
                <div class="small-badge">Simulation Design</div>
                <div class="module-title">仿真设计</div>
                <div class="module-desc">
                    面向机械臂、移动机器人与多智能体系统，协助你完成仿真平台选择、环境配置、实验指标定义和整体方案设计。
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("进入仿真设计", key="go_sim", width="stretch"):
            set_page("仿真设计")

    with col3:
        st.markdown(
            """
            <div class="module-card">
                <div class="small-badge">Academic Writing</div>
                <div class="module-title">论文撰写</div>
                <div class="module-desc">
                    提供摘要生成、引言组织、方法撰写、实验表述与学术润色支持，帮助研究者更高效地完成机器人论文写作。
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("进入论文撰写", key="go_write", width="stretch"):
            set_page("论文撰写")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-title">用户综合评价</div>', unsafe_allow_html=True)

    radar_col, insight_col = st.columns([1.15, 1], gap="large")
    scores = estimate_profile_from_history(st.session_state.history_questions)

    with radar_col:
        fig = draw_radar_chart(scores)
        st.pyplot(fig, width="content")
        plt.close(fig)

    with insight_col:
        st.markdown('<div class="info-card">', unsafe_allow_html=True)
        st.markdown("### 画像说明")
        st.write(
            "该雷达图根据使用者历史提问中的关键词、问题类型与主题覆盖情况，给出一个粗略的科研能力画像。"
        )

        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        top_2 = "、".join([item[0] for item in sorted_scores[:2]])
        bottom_2 = "、".join([item[0] for item in sorted_scores[-2:]])

        st.markdown("**综合判断**")
        st.write(f"当前使用者在 **{top_2}** 方面表现较强，后续可进一步提升 **{bottom_2}** 相关能力。")

        st.divider()
        st.markdown("**历史提问示例**")
        if st.session_state.history_questions:
            for q in st.session_state.history_questions[-5:][::-1]:
                st.markdown(f"- {q}")
        else:
            st.write("暂无历史提问数据。")

        st.markdown("</div>", unsafe_allow_html=True)

    bottom1, bottom2, bottom3 = st.columns(3, gap="large")
    with bottom1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("文献分析活跃度", f"{scores['文献理解']}/100")
        st.caption("基于论文、方法、实验等相关问题估计")
        st.markdown("</div>", unsafe_allow_html=True)
    with bottom2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("工程仿真倾向", f"{scores['工程实现']}/100")
        st.caption("基于控制、仿真、机械臂、规划等问题估计")
        st.markdown("</div>", unsafe_allow_html=True)
    with bottom3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("学术表达能力", f"{scores['科研表达']}/100")
        st.caption("基于引言、摘要、润色、写作类问题估计")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("说明：当前评分逻辑为演示版，可在后续接入更真实的用户历史数据、向量检索或评分模型。")

elif st.session_state.page == "论文阅读与评价":
    module_page(
        "论文阅读与评价",
        "围绕机器人领域论文的创新性、技术路线、实验设计与局限性进行结构化分析，帮助使用者快速完成论文理解与评价。",
        ["粘贴摘要让我总结核心贡献", "粘贴方法部分让我解释逻辑", "让我帮你写论文评价意见"],
    )

elif st.session_state.page == "仿真设计":
    module_page(
        "仿真设计",
        "面向机器人系统实验，支持场景设计、平台选择、控制流程规划、指标设定与对比实验构建。",
        ["说明机器人类型与任务目标", "补充传感器或控制方式", "让我输出完整实验方案"],
    )

elif st.session_state.page == "论文撰写":
    module_page(
        "论文撰写",
        "支持学术摘要、引言、方法、实验与结论等模块的生成和润色，帮助使用者高效组织机器人研究论文。",
        ["告诉我论文主题", "指定要写的章节", "让我生成学术化表达版本"],
    )

import os
import requests
import streamlit as st

st.set_page_config(
    page_title="AI 企业经营决策助手",
    page_icon="📊",
    layout="centered"
)

st.title("📊 AI 企业经营决策助手")
st.caption("基于大语言模型的企业经营决策辅助工具")

# 1. 企业经营数据
st.sidebar.header("企业经营概况")

users = st.sidebar.number_input("注册用户数", min_value=0, value=200)
paid_users = st.sidebar.number_input("付费用户数", min_value=0, value=12)
monthly_cost = st.sidebar.number_input(
    "月运营成本（元）", min_value=0, value=30000
)
cash = st.sidebar.number_input(
    "剩余现金（元）", min_value=0, value=180000
)

st.sidebar.caption("以上均为模拟数据。")

# 2. 计算指标
conversion = paid_users / users * 100 if users else 0
runway = cash / monthly_cost if monthly_cost else 0

col1, col2, col3 = st.columns(3)
col1.metric("付费转化率", f"{conversion:.1f}%")
col2.metric("月运营成本", f"¥{monthly_cost:,.0f}")
col3.metric("现金可支撑月数", f"{runway:.1f} 个月")

st.divider()

# 3. 用户决策输入
st.subheader("企业下一步应该采取什么行动？")

decision = st.radio(
    "请选择一项经营策略：",
    [
        "增加营销预算",
        "改善产品体验",
        "推出低价套餐",
        "先访谈用户，再决定是否投入"
    ]
)

reason = st.text_area(
    "你为什么考虑采取这项策略？",
    placeholder="例如：用户增长放缓，但目前还不清楚是价格问题还是产品体验问题。",
    height=110
)


# 4. 调用 DeepSeek API
def analyze_with_deepseek(context, choice, rationale):

    api_key = os.getenv("DEEPSEEK_API_KEY")

    if not api_key:
        raise ValueError("没有读取到 DEEPSEEK_API_KEY，请检查环境变量。")

    url = "https://api.deepseek.com/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    system_prompt = """
你是一名严谨的初创企业经营分析顾问。

你的任务是根据用户提供的经营数据和决策理由，
分析当前经营问题，并提供可执行的建议。

请遵守以下原则：
1. 区分已知事实和推测，不要编造数据。
2. 不要仅仅赞同用户的选择，要分析其合理性。
3. 识别决策中的风险和隐含假设。
4. 指出还需要收集哪些数据。
5. 建议低成本、可验证的小规模实验。

请使用中文回答，并按照以下结构输出：

一、当前经营状况
二、策略合理性分析
三、潜在收益
四、主要风险与假设
五、仍需补充的数据
六、建议开展的小规模实验
七、最终建议
"""

    user_prompt = f"""
以下是一家初创企业的模拟经营数据：

{context}

用户选择的经营策略：
{choice}

用户选择该策略的理由：
{rationale}

请结合以上信息进行经营决策分析。
"""

    payload = {
        "model": "deepseek-flash",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "temperature": 0.2,
        "thinking": {"type": "disabled"},
        "stream": False
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=60
    )

    response.raise_for_status()
    result = response.json()
    st.write(result["usage"])


    return {
    "content": result["choices"][0]["message"]["content"],
    "usage": result["usage"]
}


# 5. 生成分析报告
if st.button("开始 AI 分析", type="primary"):

    if not reason.strip():
        st.warning("请先填写你考虑这项策略的原因。")

    else:
        context = {
            "注册用户数": users,
            "付费用户数": paid_users,
            "付费转化率": f"{conversion:.1f}%",
            "月运营成本": f"{monthly_cost} 元",
            "剩余现金": f"{cash} 元",
            "现金可支撑月数": f"{runway:.1f} 个月"
        }

        with st.spinner("DeepSeek 正在分析经营决策..."):
            try:
                result = analyze_with_deepseek(
                    context,
                    decision,
                    reason
                )

                st.success("DeepSeek 分析完成！")
                st.subheader("经营决策分析报告")
                st.markdown(result)

            except requests.exceptions.HTTPError as exc:
                st.error(f"API 请求失败：{exc}")
                if exc.response is not None:
                    st.code(exc.response.text[:2000])

            except requests.exceptions.RequestException as exc:
                st.error(f"网络请求失败：{exc}")

            except (ValueError, KeyError) as exc:
                st.error(f"配置或返回数据异常：{exc}")

st.divider()

st.caption(
    "本系统使用模拟经营数据，分析结果由 DeepSeek 模型生成，"
    "仅供经营决策讨论，不构成自动化决策。"
)

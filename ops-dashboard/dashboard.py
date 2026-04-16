import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="游戏社媒运营看板", layout="wide")

st.title("🎮 游戏社媒运营数据看板")
st.markdown("> 基于实习期间运营数据构建的演示看板")

# 侧边栏筛选
st.sidebar.header("📊 数据筛选")
platform_filter = st.sidebar.multiselect(
    "选择平台",
    ["Facebook", "Instagram", "TikTok", "Twitter"],
    default=["Facebook", "Instagram", "TikTok", "Twitter"]
)

# 模拟数据
platform_data = {
    "平台": ["Facebook", "Instagram", "TikTok", "Twitter"],
    "互动率(%)": [15.2, 22.8, 18.5, 12.3],
    "粉丝数": [12500, 8900, 15600, 6700],
}
df_platform = pd.DataFrame(platform_data)

# 粉丝增长趋势
weeks = [f"第{i}周" for i in range(1, 9)]
growth_data = {
    "周数": weeks,
    "Facebook": [10000, 10500, 10800, 11200, 11500, 11800, 12200, 12500],
    "Instagram": [6000, 6400, 6800, 7200, 7700, 8200, 8600, 8900],
    "TikTok": [11000, 11800, 12500, 13300, 14000, 14700, 15200, 15600],
    "Twitter": [5000, 5200, 5400, 5600, 5900, 6200, 6500, 6700]
}
df_growth = pd.DataFrame(growth_data)

# 核心指标
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("总粉丝数", "43.7K", "+8.2%")
with col2:
    st.metric("平均互动率", "17.2%", "+2.1%")
with col3:
    st.metric("平均转化率", "5.9%", "+1.3%")
with col4:
    st.metric("总内容发布", "200+", "+15")

st.markdown("---")

# 互动率对比图
st.subheader("📱 各平台互动率对比")
filtered_df = df_platform[df_platform["平台"].isin(platform_filter)]
fig1, ax1 = plt.subplots()
bars = ax1.bar(filtered_df["平台"], filtered_df["互动率(%)"], color=["#4267B2", "#E4405F", "#000000", "#1DA1F2"])
ax1.set_ylabel("互动率 (%)")
for bar, val in zip(bars, filtered_df["互动率(%)"]):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, f"{val}%", ha="center")
st.pyplot(fig1)

st.markdown("---")

# 粉丝增长趋势
st.subheader("📈 近8周粉丝增长趋势")
selected_platforms = [p for p in platform_filter if p in df_growth.columns]
fig2, ax2 = plt.subplots(figsize=(10, 5))
for platform in selected_platforms:
    ax2.plot(df_growth["周数"], df_growth[platform], marker="o", label=platform, linewidth=2)
ax2.set_xlabel("周数")
ax2.set_ylabel("粉丝数")
ax2.legend()
ax2.grid(True, alpha=0.3)
st.pyplot(fig2)

st.caption("数据基于实习期间运营表现整理 | 更新于 2026年4月")

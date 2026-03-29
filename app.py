import streamlit as st

st.set_page_config(page_title="產品定價計算器", page_icon="💰")
st.title("📊 Foodie定價計算器")

# 左側邊欄設定固定參數
st.sidebar.header("固定參數設定")
platform_shipping = st.sidebar.number_input("平台固定運費 ($)", value=2.30)
platform_fee_rate = st.sidebar.slider("平台抽成總比例 (%)", 0.0, 30.0, 17.3) / 100

# 主介面輸入
col1, col2 = st.columns(2)
with col1:
    cost = st.number_input("產品原始成本 ($)", min_value=0.0, step=0.1, value=10.0)
    weight_shipping = st.number_input("產品重量運費 ($)", min_value=0.0, step=0.1, value=1.5)

with col2:
    target_margin = st.slider("期望獲利率 (%)", 5.0, 50.0, 20.0) / 100

# 計算邏輯： 售價 = (成本 + 重量運費 + 平台運費) / (1 - 平台抽成率 - 獲利率)
denominator = 1 - platform_fee_rate - target_margin

if denominator > 0:
    suggested_price = (cost + weight_shipping + platform_shipping) / denominator
    profit = suggested_price * target_margin
    
    st.divider()
    st.header(f"💡 建議售價： **${suggested_price:.2f}**")
    
    # 數據拆解表
    st.table({
        "項目": ["產品成本", "重量運費", "平台運費", "平台抽成", "純利潤"],
        "金額 ($)": [
            f"{cost:.2f}",
            f"{weight_shipping:.2f}",
            f"{platform_shipping:.2f}",
            f"{suggested_price * platform_fee_rate:.2f}",
            f"{profit:.2f}"
        ]
    })
else:
    st.error("⚠️ 抽成率與獲利率總和過高，請調低期望獲利。")
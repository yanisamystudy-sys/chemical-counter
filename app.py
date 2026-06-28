import streamlit as st

st.set_page_config(page_title="ระบบนับสาร", layout="wide")

st.title("🧮 ระบบนับจำนวนสาร")

#-------------------------
# เลือกประเภทสาร
#-------------------------
chemical = st.selectbox(
    "ประเภทสาร",
    ["สาร A (25 กก./ถุง)",
     "สาร B (50 กก./ถุง)",
     "สาร C (25 กก./ถุง)"]
)

weight = 25 if "25" in chemical else 50

#-------------------------
# จำนวนชั้น
#-------------------------
layers = st.selectbox(
    "จำนวนชั้น",
    range(1,11)
)

st.divider()

total_bags = 0

for i in range(layers):

    st.subheader(f"ชั้นที่ {i+1}")

    c1,c2,c3,c4 = st.columns(4)

    width = c1.number_input(
        "กว้าง",
        min_value=0,
        step=1,
        key=f"w{i}"
    )

    length = c2.number_input(
        "ยาว",
        min_value=0,
        step=1,
        key=f"l{i}"
    )

    height = c3.number_input(
        "สูง",
        min_value=0,
        step=1,
        key=f"h{i}"
    )

    extra = c4.number_input(
        "เศษ",
        min_value=0,
        step=1,
        key=f"e{i}"
    )

    bags = width*length*height+extra

    st.write(f"📦 ชั้นนี้ = **{int(bags)} ถุง**")

    total_bags += bags

st.divider()

kg = total_bags * weight

ton = kg / 1000

col1,col2,col3 = st.columns(3)

col1.metric(
    "📦 จำนวนถุง",
    f"{int(total_bags):,}"
)

col2.metric(
    "⚖️ กิโลกรัม",
    f"{kg:,.0f}"
)

col3.metric(
    "🚛 ตัน",
    f"{ton:,.2f}"
)
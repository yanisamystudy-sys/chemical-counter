import streamlit as st
import pandas as pd

st.set_page_config(page_title="ระบบนับสาร", layout="wide")

st.title("🧮 ระบบนับจำนวนสาร")

#-------------------------
# เลือกประเภทสาร
#-------------------------
chemical = st.selectbox(
    "ประเภทสาร",
    ["สาร : สูตร 1 (25 กก./ถุง)",
     "สาร : สูตร 4 (50 กก./ถุง)",
     "สาร : สูตร 8 (25 กก./ถุง)"]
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

summary = []
total_bags = 0

for i in range(layers):

    st.subheader(f"ชั้นที่ {i+1}")

    c1, c2, c3, c4 = st.columns(4)

    width = c1.number_input("กว้าง", min_value=0, step=1, key=f"w{i}")
    length = c2.number_input("ยาว", min_value=0, step=1, key=f"l{i}")
    height = c3.number_input("สูง", min_value=0, step=1, key=f"h{i}")
    extra = c4.number_input("เศษ", min_value=0, step=1, key=f"e{i}")

    bags = width * length * height + extra

    # ต้องอยู่ใน for
    summary.append({
    "ชั้น": i + 1,
    "สูตรคำนวณ": f"{int(width)} × {int(length)} × {int(height)} + {int(extra)}",
    "จำนวนถุง": int(bags),
    "กิโลกรัม": f"{bags * weight:,.0f}",
    "ตัน": f"{bags * weight / 1000:,.2f}"
})

    total_bags += bags

# ==========================
# คำนวณน้ำหนักรวม
# ==========================
kg = total_bags * weight
ton = kg / 1000

# ==========================
# KPI
# ==========================
st.subheader(f"📦 สารที่กำลังนับ : {chemical}")
col1, col2, col3 = st.columns(3)

col1.metric("📦 จำนวนถุง", f"{int(total_bags):,}")
col2.metric("⚖️ กิโลกรัม", f"{kg:,.0f}")
col3.metric("🚛 ตัน", f"{ton:,.2f}")

st.divider()

st.subheader("📋 สรุปการนับแต่ละชั้น")

df = pd.DataFrame(summary)

# เพิ่มแถวรวม
df.loc[len(df)] = {
    "ชั้น": "รวม",
    "สูตรคำนวณ": "",
    "จำนวนถุง": int(total_bags),
    "กิโลกรัม": f"{total_bags * weight:,.0f}",
    "ตัน": f"{total_bags * weight / 1000:,.2f}"
}

st.table(df)
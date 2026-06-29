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

method = st.radio(
    "วิธีการจัดวาง",
    ["วางเป็นชั้น", "วางบนพาเลท", "ทั้งสองแบบ"],
    horizontal=True
)

total_bags = 0
pallet_bags = 0
summary = []

if method in ["วางเป็นชั้น", "ทั้งสองแบบ"]:
    layers = st.selectbox(
        "จำนวนชั้น",
        range(1,11)
    )
    st.subheader("🚛 การวางแบบชั้น")

    for i in range(layers):

        st.subheader(f"ชั้นที่ {i+1}")

        c1, c2, c3, c4 = st.columns(4)

        width = c1.number_input("กว้าง", min_value=0, step=1, key=f"w{i}")
        length = c2.number_input("ยาว", min_value=0, step=1, key=f"l{i}")
        height = c3.number_input("สูง", min_value=0, step=1, key=f"h{i}")
        extra = c4.number_input("เศษ", min_value=0, step=1, key=f"e{i}")

        bags = width * length * height + extra

        summary.append({
            "ชั้น": i + 1,
            "สูตรคำนวณ": f"{int(width)} × {int(length)} × {int(height)} + {int(extra)} = {int(bags)}",
            "จำนวนถุง": int(bags),
            "กิโลกรัม": f"{bags * weight:,.0f}",
            "ตัน": f"{bags * weight / 1000:,.2f}"
        })

        total_bags += bags
if method in ["วางบนพาเลท", "ทั้งสองแบบ"]:

    st.subheader("🚛 การวางบนพาเลท")

    p1 = st.number_input("พาเลท 1 ตัน", 0, step=1)
    p15 = st.number_input("พาเลท 1.5 ตัน", 0, step=1)
    p2 = st.number_input("พาเลท 2 ตัน", 0, step=1)

    bag_1 = int(1000 / weight)
    bag_15 = int(1500 / weight)
    bag_2 = int(2000 / weight)

    pallet_bags = (
        p1 * bag_1 +
        p15 * bag_15 +
        p2 * bag_2
    )

st.divider()

grand_total = total_bags + pallet_bags

kg = grand_total * weight
ton = kg / 1000

st.write("การจัดวางแบบชั้น =", total_bags)
st.write("การจัดวางแบบพาเลท =", pallet_bags)

# ==========================
# KPI
# ==========================
st.subheader(f"📦 สารที่กำลังนับ : {chemical}")
col1, col2, col3 = st.columns(3)

col1.metric("📦 จำนวนถุง", f"{int(grand_total):,}")
col2.metric("⚖️ กิโลกรัม", f"{kg:,.0f}")
col3.metric("🚛 ตัน", f"{ton:,.2f}")

st.divider()

if len(summary) > 0:

    st.divider()
    st.subheader("📋 สรุปการนับแต่ละชั้น")

    df = pd.DataFrame(summary)

    df.loc[len(df)] = {
        "ชั้น": "รวม",
        "สูตรคำนวณ": "",
        "จำนวนถุง": int(grand_total),
        "กิโลกรัม": f"{grand_total * weight:,.0f}",
        "ตัน": f"{grand_total * weight / 1000:,.2f}"
    }

    st.table(df)
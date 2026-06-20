import streamlit as st
import pandas as pd

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Smart Bill Calculator",
    page_icon="🧾",
    layout="centered"
)

# -------------------------------
# Custom CSS: Blue + Black Theme
# -------------------------------
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #020617, #0f172a, #1e3a8a);
        color: white;
    }

    .main-title {
        text-align: center;
        color: #38bdf8;
        font-size: 42px;
        font-weight: bold;
        margin-bottom: 10px;
    }

    .sub-title {
        text-align: center;
        color: #cbd5e1;
        font-size: 18px;
        margin-bottom: 30px;
    }

    .bill-box {
        background-color: #020617;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #38bdf8;
        box-shadow: 0px 0px 15px rgba(56, 189, 248, 0.4);
        margin-top: 20px;
    }

    .success-box {
        background-color: #0f172a;
        padding: 18px;
        border-radius: 12px;
        border-left: 6px solid #22c55e;
        color: white;
        font-size: 20px;
        font-weight: bold;
    }

    div[data-testid="stMetricValue"] {
        color: #38bdf8;
    }

    label {
        color: #e0f2fe !important;
        font-weight: 600 !important;
    }

    .stButton > button {
        background-color: #2563eb;
        color: white;
        border-radius: 10px;
        border: none;
        padding: 10px 22px;
        font-weight: bold;
    }

    .stButton > button:hover {
        background-color: #38bdf8;
        color: black;
    }
</style>
""", unsafe_allow_html=True)


# -------------------------------
# Original Function Logic
# -------------------------------
def price_calculator(item_price, item_quantity, offer_per=0):
    final_price = (item_price * item_quantity) * (1 - offer_per / 100)
    return final_price


# -------------------------------
# Session State
# -------------------------------
if "bill_items" not in st.session_state:
    st.session_state["bill_items"] = []

if "bill_amount" not in st.session_state:
    st.session_state["bill_amount"] = 0


# -------------------------------
# Header
# -------------------------------
st.markdown('<div class="main-title">🧾 Smart Bill Calculator</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Blue & Black Theme Billing App using Streamlit</div>',
    unsafe_allow_html=True
)


# -------------------------------
# Input Form
# -------------------------------
st.markdown("### 🛒 Add Item Details")

with st.form("billing_form", clear_on_submit=True):

    item_name = st.text_input("Enter Item Name", placeholder="Example: Rice")

    col1, col2 = st.columns(2)

    with col1:
        item_price = st.number_input(
            "Enter Item Price ₹",
            min_value=0.0,
            step=1.0,
            format="%.2f"
        )

    with col2:
        item_quantity = st.number_input(
            "Enter Item Quantity",
            min_value=1,
            step=1
        )

    offer_per = st.number_input(
        "Offer / Discount Percentage",
        min_value=0.0,
        max_value=100.0,
        value=10.0,
        step=1.0
    )

    submitted = st.form_submit_button("➕ Add Item")

    if submitted:
        if item_name.strip() == "":
            st.error("Please enter item name.")
        elif item_price <= 0:
            st.error("Please enter a valid item price.")
        else:
            temp_price = price_calculator(item_price, item_quantity, offer_per)

            st.session_state["bill_items"].append({
                "Item Name": item_name,
                "Price": item_price,
                "Quantity": item_quantity,
                "Discount %": offer_per,
                "Final Price": temp_price
            })

            st.session_state["bill_amount"] += temp_price

            st.success(f"{item_name} added successfully!")


# -------------------------------
# Current Bill Summary
# -------------------------------
st.markdown("## 📋 Current Bill Summary")

if len(st.session_state["bill_items"]) > 0:

    df = pd.DataFrame(st.session_state["bill_items"])

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    bill_amount = df["Final Price"].sum()
    total_quantity = df["Quantity"].sum()
    total_items = len(df)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Items", total_items)

    with col2:
        st.metric("Total Quantity", int(total_quantity))

    with col3:
        st.metric("Bill Amount", f"₹{bill_amount:.2f}")

    st.markdown(
        f"""
        <div class="bill-box">
            <div class="success-box">
                ✅ Final Bill Amount: ₹{bill_amount:.2f}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🔄 Reset Bill"):
            st.session_state["bill_items"] = []
            st.session_state["bill_amount"] = 0
            st.rerun()

    with col2:
        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Bill CSV",
            data=csv,
            file_name="bill_summary.csv",
            mime="text/csv"
        )

else:
    st.info("No items added yet. Please add an item to start billing.")


# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:#94a3b8;'>Created with Python + Streamlit</p>",
    unsafe_allow_html=True
)
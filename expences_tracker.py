# streamlit application

import streamlit as st
import pandas as pd
from datetime import date

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Kharcha Tracker 💸",
    page_icon="💸",
    layout="wide",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    min-height: 100vh;
}

/* Title */
h1 {
    font-family: 'Syne', sans-serif !important;
    font-weight: 800 !important;
    font-size: 2.8rem !important;
    background: linear-gradient(90deg, #f7971e, #ffd200);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: -1px;
}

h2, h3 {
    font-family: 'Syne', sans-serif !important;
    color: #f0e6ff !important;
}

/* Metric cards */
[data-testid="metric-container"] {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.13);
    border-radius: 16px;
    padding: 20px;
    backdrop-filter: blur(10px);
}
[data-testid="metric-container"] label {
    color: #c4b5fd !important;
    font-size: 0.8rem !important;
    text-transform: uppercase;
    letter-spacing: 1px;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: #ffd200 !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 2rem !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: rgba(15, 12, 41, 0.85) !important;
    border-right: 1px solid rgba(255,255,255,0.08);
}
[data-testid="stSidebar"] * {
    color: #e0d7ff !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #f7971e, #ffd200) !important;
    color: #0f0c29 !important;
    font-weight: 700 !important;
    font-family: 'Syne', sans-serif !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.55rem 1.5rem !important;
    letter-spacing: 0.5px;
    transition: opacity 0.2s;
}
.stButton > button:hover {
    opacity: 0.85;
}

/* Input labels */
label, .stSelectbox label, .stNumberInput label, .stTextInput label, .stDateInput label, .stTextArea label {
    color: #c4b5fd !important;
    font-size: 0.85rem !important;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.8px;
}

/* Input boxes */
.stTextInput input, .stNumberInput input, .stDateInput input {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(200,180,255,0.25) !important;
    border-radius: 8px !important;
    color: #f0e6ff !important;
}
.stSelectbox > div > div {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(200,180,255,0.25) !important;
    border-radius: 8px !important;
    color: #f0e6ff !important;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.1);
}

/* Success / warning */
.stSuccess, .stWarning, .stInfo {
    border-radius: 10px !important;
}

/* Divider */
hr {
    border-color: rgba(255,255,255,0.1) !important;
}

/* Tab */
.stTabs [role="tab"] {
    font-family: 'Syne', sans-serif;
    color: #a78bfa !important;
    font-weight: 600;
}
.stTabs [role="tab"][aria-selected="true"] {
    color: #ffd200 !important;
    border-bottom: 2px solid #ffd200 !important;
}

/* Category badge colors */
.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# ── Session State ─────────────────────────────────────────────────────────────
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# ── Category config ───────────────────────────────────────────────────────────
CATEGORIES = ["Food 🍔", "Travel ✈️", "Makeup 💄", "Books 📚", "Shopping 🛍️", "Entertainment 🎬", "Health 💊", "Other 📦"]

CATEGORY_COLORS = {
    "Food 🍔": "#f59e0b",
    "Travel ✈️": "#3b82f6",
    "Makeup 💄": "#ec4899",
    "Books 📚": "#10b981",
    "Shopping 🛍️": "#8b5cf6",
    "Entertainment 🎬": "#ef4444",
    "Health 💊": "#06b6d4",
    "Other 📦": "#6b7280",
}

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("# 💸 Kharcha Tracker")
st.markdown("<p style='color:#a78bfa; font-size:1.05rem; margin-top:-10px;'>Apna har kharcha track karo — smart tarike se.</p>", unsafe_allow_html=True)
st.markdown("---")

# ── Sidebar – Add Expense ──────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ➕ Naya Kharcha Daalo")
    st.markdown("")

    exp_date   = st.date_input("Date", value=date.today())
    category   = st.selectbox("Category", CATEGORIES)
    description = st.text_input("Description", placeholder="e.g. Lunch at dhaba")
    amount     = st.number_input("Amount (₹)", min_value=0.0, step=10.0, format="%.2f")

    st.markdown("")
    add_btn = st.button("✅  Add Expense", use_container_width=True)

    if add_btn:
        if description.strip() == "":
            st.warning("⚠️ Description khaali nahi honi chahiye!")
        elif amount <= 0:
            st.warning("⚠️ Amount zero nahi ho sakta!")
        else:
            st.session_state.expenses.append({
                "date": str(exp_date),
                "category": category,
                "description": description.strip(),
                "amount": amount,
            })
            st.success(f"🎉 ₹{amount:.0f} ka kharcha add ho gaya!")
            st.balloons()

    st.markdown("---")
    if st.button("🗑️  Sab Clear Karo", use_container_width=True):
        st.session_state.expenses = []
        st.info("Sabhi kharche delete ho gaye.")

# ── Main Area ──────────────────────────────────────────────────────────────────
expenses = st.session_state.expenses

# KPI row
total   = sum(e["amount"] for e in expenses)
count   = len(expenses)
avg     = (total / count) if count else 0

c1, c2, c3 = st.columns(3)
c1.metric("💰 Total Kharcha", f"₹ {total:,.2f}")
c2.metric("🧾 Total Entries", count)
c3.metric("📊 Average per Entry", f"₹ {avg:,.2f}")

st.markdown("")
tab1, tab2, tab3 = st.tabs(["📋  Saare Kharche", "📊  Category Breakdown", "📅  Timeline"])

# ── Tab 1: All Expenses ────────────────────────────────────────────────────────
with tab1:
    if not expenses:
        st.markdown("""
        <div style='text-align:center; padding:60px 0; color:#a78bfa;'>
            <div style='font-size:4rem;'>🛒</div>
            <h3 style='color:#a78bfa !important;'>Abhi koi kharcha nahi!</h3>
            <p style='color:#7c6fa0;'>Sidebar se pehla kharcha daalo.</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        df = pd.DataFrame(expenses)
        df.index = range(1, len(df) + 1)
        df.columns = ["Date", "Category", "Description", "Amount (₹)"]

        # Filter
        fcol1, fcol2 = st.columns([2, 1])
        with fcol1:
            search = st.text_input("🔍 Search by description", placeholder="Type to filter...")
        with fcol2:
            filter_cat = st.selectbox("Filter by Category", ["All"] + CATEGORIES)

        filtered = df.copy()
        if search:
            filtered = filtered[filtered["Description"].str.contains(search, case=False)]
        if filter_cat != "All":
            filtered = filtered[filtered["Category"] == filter_cat]

        st.dataframe(
            filtered.style.format({"Amount (₹)": "₹ {:,.2f}"}),
            use_container_width=True,
            height=380,
        )
        st.markdown(f"<p style='color:#a78bfa; font-size:0.85rem;'>Showing {len(filtered)} of {count} entries</p>", unsafe_allow_html=True)

# ── Tab 2: Category Breakdown ──────────────────────────────────────────────────
with tab2:
    if not expenses:
        st.info("Pehle kuch kharche daalo!")
    else:
        df2 = pd.DataFrame(expenses)
        cat_summary = df2.groupby("category")["amount"].agg(["sum", "count"]).reset_index()
        cat_summary.columns = ["Category", "Total (₹)", "Count"]
        cat_summary = cat_summary.sort_values("Total (₹)", ascending=False)

        col_a, col_b = st.columns([1, 1])

        with col_a:
            st.markdown("#### 🏷️ Category-wise Summary")
            st.dataframe(
                cat_summary.style.format({"Total (₹)": "₹ {:,.2f}"}),
                use_container_width=True,
                hide_index=True,
            )

        with col_b:
            st.markdown("#### 🍩 Spending Distribution")
            # Use st.bar_chart with renamed index
            chart_data = cat_summary.set_index("Category")["Total (₹)"]
            st.bar_chart(chart_data, use_container_width=True, color="#ffd200")

        # Biggest spend
        if len(cat_summary):
            top_cat = cat_summary.iloc[0]
            st.success(f"🏆 Sabse zyada kharch: **{top_cat['Category']}** — ₹{top_cat['Total (₹)']:,.2f} ({int(top_cat['Count'])} entries)")

# ── Tab 3: Timeline ────────────────────────────────────────────────────────────
with tab3:
    if not expenses:
        st.info("Pehle kuch kharche daalo!")
    else:
        df3 = pd.DataFrame(expenses)
        df3["date"] = pd.to_datetime(df3["date"])
        daily = df3.groupby("date")["amount"].sum().reset_index()
        daily.columns = ["Date", "Daily Total (₹)"]
        daily = daily.sort_values("Date")

        st.markdown("#### 📅 Din-dar-din Kharcha")
        st.line_chart(daily.set_index("Date"), use_container_width=True, color="#f7971e")

        max_day = daily.loc[daily["Daily Total (₹)"].idxmax()]
        st.info(f"📌 Sabse bada kharche wala din: **{max_day['Date'].strftime('%d %b %Y')}** — ₹{max_day['Daily Total (₹)']:,.2f}")

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:#4a3f6b; font-size:0.8rem;'>Made with ❤️ using Streamlit • Kharcha Tracker v1.0</p>",
    unsafe_allow_html=True
)
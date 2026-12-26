import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# =========================================================
# 1. CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Sales Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA_PATH = Path("data/transaksi_penjualan.csv")

BG = "#F5F7F2"
DARK = "#203B30"
GREEN = "#426B50"
SAGE = "#91A98B"
MUTED = "#78847B"
BORDER = "#E5EAE2"

PALETTE = [
    "#426B50",
    "#91A98B",
    "#D5A477",
    "#7899A1",
    "#A99BB8",
    "#C7B978"
]


# =========================================================
# 2. CUSTOM CSS - COMPLETE CONTRAST FIX
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

/* =========================================
   GLOBAL
========================================= */

:root {
    --bg: #F5F7F2;
    --dark: #203B30;
    --green: #426B50;
    --muted: #78847B;
    --border: #E5EAE2;
}

.stApp {
    background: var(--bg) !important;
    color: var(--dark) !important;
    font-family: 'DM Sans', sans-serif !important;
}

.block-container {
    max-width: 1200px;
    padding: 2rem 3rem 4rem;
}

/* =========================================
   GLOBAL TEXT COLOR
========================================= */

.stApp p,
.stApp li,
.stApp label,
.stApp small {
    color: #35483C;
}

/* Headings */

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5,
.stApp h6 {
    color: #203B30 !important;
    font-family: 'Manrope', sans-serif !important;
}

/* Markdown */

.stMarkdown p,
.stMarkdown li,
.stMarkdown strong {
    color: #35483C;
}

/* Caption */

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: #78847B !important;
}

/* Widget labels */

[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label {
    color: #35483C !important;
}

/* =========================================
   SIDEBAR
========================================= */

section[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 1px solid #E5EAE2;
}

section[data-testid="stSidebar"] > div {
    padding: 1.5rem 1.2rem;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] small,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #35483C !important;
}

/* =========================================
   BRAND
========================================= */

.brand-box {
    background: #203B30;
    border-radius: 12px;
    padding: 22px;
    margin-bottom: 28px;
}

.brand-box .brand-label {
    color: #C7D9C5 !important;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
}

.brand-box .brand-name {
    color: #FFFFFF !important;
    font-family: 'Manrope', sans-serif;
    font-size: 25px;
    font-weight: 800;
    margin-top: 10px;
}

.brand-box .brand-sub {
    color: #D3DED2 !important;
    font-size: 11px;
    margin-top: 5px;
}

/* =========================================
   HEADER
========================================= */

.eyebrow {
    font-size: 10px;
    letter-spacing: 2.5px;
    color: #68856D !important;
    font-weight: 800;
    margin-bottom: 10px;
}

.main-heading {
    font-family: 'Manrope', sans-serif;
    font-size: clamp(30px, 4vw, 43px);
    line-height: 1.2;
    letter-spacing: -1.8px;
    font-weight: 800;
    color: #203B30 !important;
}

.subtitle {
    color: #78847B !important;
    font-size: 13px;
    margin-top: 12px;
    line-height: 1.8;
}

/* =========================================
   HERO
========================================= */

.hero {
    background: linear-gradient(110deg, #203B30, #355B43);
    border-radius: 12px;
    padding: 34px;
    margin: 25px 0 35px;
}

.hero .hero-label {
    color: #C7D9C5 !important;
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 800;
}

.hero .hero-heading {
    color: #FFFFFF !important;
    font-family: 'Manrope', sans-serif;
    font-size: clamp(23px, 3vw, 31px);
    font-weight: 800;
    margin-top: 13px;
    line-height: 1.4;
}

.hero .hero-description {
    color: #E0EADF !important;
    font-size: 12px;
    margin-top: 12px;
    line-height: 1.8;
}

/* =========================================
   SECTION
========================================= */

.section-title {
    font-family: 'Manrope', sans-serif;
    color: #203B30 !important;
    font-size: 20px;
    font-weight: 800;
    margin-top: 30px;
    line-height: 1.5;
}

.section-description {
    color: #78847B !important;
    font-size: 12px;
    margin-top: 4px;
    margin-bottom: 18px;
    line-height: 1.7;
}

/* =========================================
   METRICS
========================================= */

[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid #E5EAE2;
    border-radius: 10px;
    padding: 17px 20px;
    margin-bottom: 9px;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] * {
    color: #64736A !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {
    color: #203B30 !important;
    -webkit-text-fill-color: #203B30 !important;
    font-family: 'Manrope', sans-serif !important;
    font-size: clamp(18px, 2.3vw, 25px) !important;
    font-weight: 800 !important;
    overflow-wrap: anywhere;
}

/* =========================================
   INPUTS
========================================= */

.stApp input,
.stApp textarea {
    color: #203B30 !important;
    -webkit-text-fill-color: #203B30 !important;
    background: #FFFFFF !important;
}

.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #89958D !important;
    -webkit-text-fill-color: #89958D !important;
}

/* Select box */

div[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border-color: #DCE4DA !important;
    border-radius: 7px !important;
}

div[data-baseweb="select"] span,
div[data-baseweb="select"] div {
    color: #203B30 !important;
}

/* Dropdown menu */

[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="popover"] *,
[data-baseweb="menu"] * {
    color: #203B30 !important;
}

[role="option"] {
    color: #203B30 !important;
    background: #FFFFFF !important;
}

[role="option"]:hover {
    background: #EAF0E7 !important;
}

/* Multiselect tags */

[data-baseweb="tag"] {
    background: #426B50 !important;
    border-color: #426B50 !important;
}

[data-baseweb="tag"] span {
    color: #FFFFFF !important;
}

[data-baseweb="tag"] svg {
    fill: #FFFFFF !important;
}

/* Date input */

[data-testid="stDateInput"] input {
    background: #FFFFFF !important;
    color: #203B30 !important;
}

/* =========================================
   RADIO NAVIGATION
========================================= */

div[role="radiogroup"] {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}

div[role="radiogroup"] label {
    background: #FFFFFF !important;
    border: 1px solid #E5EAE2;
    border-radius: 7px;
    padding: 8px 15px;
}

div[role="radiogroup"] label,
div[role="radiogroup"] label * {
    color: #35483C !important;
    font-size: 12px !important;
    font-weight: 600;
}

div[role="radiogroup"] label[data-checked="true"] {
    background: #426B50 !important;
    border-color: #426B50 !important;
}

div[role="radiogroup"] label[data-checked="true"],
div[role="radiogroup"] label[data-checked="true"] * {
    color: #FFFFFF !important;
}

/* =========================================
   FILE UPLOADER
========================================= */

[data-testid="stFileUploader"] {
    background: #F7F9F5 !important;
    border: 1px dashed #B7C7B3;
    border-radius: 9px;
    padding: 8px;
}

[data-testid="stFileUploaderDropzone"] {
    background: #F1F5EE !important;
    border-color: #B7C7B3 !important;
}

[data-testid="stFileUploaderDropzone"] *,
[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] p {
    color: #35483C !important;
}

[data-testid="stFileUploaderDropzone"] button {
    background: #203B30 !important;
    color: #FFFFFF !important;
    border: none !important;
}

/* =========================================
   BUTTONS
========================================= */

.stButton button,
.stDownloadButton button {
    background: #426B50 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #426B50 !important;
    border-radius: 7px !important;
    font-weight: 600;
    min-height: 40px;
}

.stButton button *,
.stDownloadButton button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #203B30 !important;
    border-color: #203B30 !important;
}

/* =========================================
   PLOTLY CHART
========================================= */

div[data-testid="stPlotlyChart"] {
    background: #FFFFFF !important;
    border: 1px solid #E5EAE2;
    border-radius: 10px;
    padding: 10px;
    margin-bottom: 20px;
    width: 100%;
    overflow: hidden;
}

/* =========================================
   DATAFRAME
========================================= */

div[data-testid="stDataFrame"] {
    background: #FFFFFF !important;
    border: 1px solid #E5EAE2;
    border-radius: 9px;
    overflow: hidden;
}

/* =========================================
   ALERT
========================================= */

[data-testid="stAlert"] {
    border-radius: 8px;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #203B30 !important;
}

/* =========================================
   FOOTER
========================================= */

.footer {
    border-top: 1px solid #E5EAE2;
    margin-top: 45px;
    padding-top: 20px;
    color: #64736A !important;
    font-size: 11px;
    line-height: 1.8;
}

.footer strong {
    color: #426B50 !important;
}

/* =========================================
   RESPONSIVE
========================================= */

@media(max-width: 700px) {

    .block-container {
        padding: 1.2rem 1rem 2rem;
    }

    .hero {
        padding: 23px;
    }

    .main-heading {
        font-size: 30px;
    }

    div[role="radiogroup"] label {
        padding: 7px 10px;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. HELPER FUNCTIONS
# =========================================================

def rupiah(value):
    return "Rp " + f"{value:,.0f}".replace(",", ".")


def number(value):
    return f"{value:,.0f}".replace(",", ".")


def section(title, description=""):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )

    if description:
        st.markdown(
            f'<div class="section-description">{description}</div>',
            unsafe_allow_html=True
        )


def plot_chart(fig, height=360):

    fig.update_layout(
        template="plotly_white",
        height=height,
        autosize=True,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            size=12,
            color="#35483C"
        ),
        margin=dict(
            l=65,
            r=35,
            t=35,
            b=65
        ),
        hoverlabel=dict(
            bgcolor="#203B30",
            font_color="#FFFFFF"
        )
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#EAEFE8",
        zeroline=False,
        automargin=True,
        tickfont=dict(color="#53635A"),
        title_font=dict(color="#35483C")
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#EAEFE8",
        zeroline=False,
        automargin=True,
        tickfont=dict(color="#53635A"),
        title_font=dict(color="#35483C")
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": False,
            "responsive": True
        }
    )


# =========================================================
# 4. DATA PROCESSING
# =========================================================

REQUIRED_COLUMNS = [
    "transaction_id",
    "tanggal",
    "customer_id",
    "produk",
    "kategori",
    "wilayah",
    "kanal",
    "jumlah",
    "harga_satuan",
    "diskon",
    "total_penjualan"
]


@st.cache_data
def load_data(file_bytes=None):

    if file_bytes is not None:

        from io import BytesIO

        return pd.read_csv(
            BytesIO(file_bytes)
        )

    return pd.read_csv(DATA_PATH)


def prepare_data(raw):

    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in raw.columns
    ]

    if missing:
        raise ValueError(
            "Kolom dataset tidak lengkap: "
            + ", ".join(missing)
        )

    df = raw[REQUIRED_COLUMNS].copy()

    df["tanggal"] = pd.to_datetime(
        df["tanggal"],
        errors="coerce"
    )

    numeric_columns = [
        "jumlah",
        "harga_satuan",
        "diskon",
        "total_penjualan"
    ]

    for col in numeric_columns:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    text_columns = [
        "transaction_id",
        "customer_id",
        "produk",
        "kategori",
        "wilayah",
        "kanal"
    ]

    for col in text_columns:

        df[col] = (
            df[col]
            .astype("string")
            .str.strip()
        )

    df = df.dropna(
        subset=[
            "tanggal",
            "transaction_id",
            "customer_id",
            "total_penjualan"
        ]
    )

    df = df.drop_duplicates(
        subset=["transaction_id"],
        keep="first"
    )

    df["jumlah"] = df["jumlah"].fillna(0)
    df["harga_satuan"] = df["harga_satuan"].fillna(0)
    df["diskon"] = df["diskon"].fillna(0)

    return df


# =========================================================
# 5. SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("""
    <div class="brand-box">
        <div class="brand-label">BUSINESS INTELLIGENCE</div>
        <div class="brand-name">Sales Desk</div>
        <div class="brand-sub">Sales analytics workspace</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Data source")

    uploaded_file = st.file_uploader(
        "Upload dataset CSV",
        type=["csv"]
    )


# =========================================================
# 6. LOAD DATASET
# =========================================================

try:

    if uploaded_file is not None:

        raw_data = load_data(
            uploaded_file.getvalue()
        )

        source_name = uploaded_file.name

    elif DATA_PATH.exists():

        raw_data = load_data()

        source_name = DATA_PATH.name

    else:

        st.error(
            "Dataset tidak ditemukan. "
            "Silakan upload file CSV terlebih dahulu."
        )

        st.stop()

    df = prepare_data(raw_data)

    if df.empty:

        st.error(
            "Dataset tidak memiliki transaksi valid."
        )

        st.stop()

except Exception as error:

    st.error(
        f"Terjadi kesalahan: {error}"
    )

    st.stop()


# =========================================================
# 7. SIDEBAR FILTER
# =========================================================

min_date = df["tanggal"].min().date()
max_date = df["tanggal"].max().date()

with st.sidebar:

    st.divider()

    st.markdown("### Data filters")

    date_range = st.date_input(
        "Periode transaksi",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    categories = sorted(
        df["kategori"].dropna().unique().tolist()
    )

    regions = sorted(
        df["wilayah"].dropna().unique().tolist()
    )

    channels = sorted(
        df["kanal"].dropna().unique().tolist()
    )

    selected_categories = st.multiselect(
        "Kategori produk",
        categories,
        default=categories
    )

    selected_regions = st.multiselect(
        "Wilayah",
        regions,
        default=regions
    )

    selected_channels = st.multiselect(
        "Kanal penjualan",
        channels,
        default=channels
    )

    st.divider()

    st.caption("DATASET AKTIF")

    st.write(source_name)

    st.caption(
        f"{number(len(df))} transaksi tersedia"
    )

    if st.button(
        "Reset seluruh filter",
        use_container_width=True
    ):

        st.rerun()


# =========================================================
# 8. APPLY FILTER
# =========================================================

if len(date_range) == 2:

    start_date, end_date = date_range

else:

    start_date, end_date = min_date, max_date


filtered = df[
    (df["tanggal"].dt.date >= start_date) &
    (df["tanggal"].dt.date <= end_date) &
    (df["kategori"].isin(selected_categories)) &
    (df["wilayah"].isin(selected_regions)) &
    (df["kanal"].isin(selected_channels))
].copy()


if filtered.empty:

    st.markdown(
        '<div class="main-heading">Sales Intelligence</div>',
        unsafe_allow_html=True
    )

    st.warning(
        "Tidak ada transaksi yang sesuai dengan filter. "
        "Silakan ubah periode atau pilihan filter."
    )

    st.stop()


# =========================================================
# 9. KPI CALCULATION
# =========================================================

revenue = filtered["total_penjualan"].sum()

transactions = filtered["transaction_id"].nunique()

customers = filtered["customer_id"].nunique()

units = filtered["jumlah"].sum()

average = (
    revenue / transactions
    if transactions > 0 else 0
)

highest = filtered["total_penjualan"].max()

period_text = (
    f"{pd.Timestamp(start_date).strftime('%d %b %Y')} "
    f"— {pd.Timestamp(end_date).strftime('%d %b %Y')}"
)


# =========================================================
# 10. MAIN HEADER & NAVIGATION
# =========================================================

st.markdown("""
<div class="eyebrow">
    BUSINESS INTELLIGENCE / SALES DEPARTMENT
</div>

<div class="main-heading">
    Sales Intelligence
</div>

<div class="subtitle">
    Understand your sales performance.
    Explore business patterns and make data-driven decisions.
</div>
""", unsafe_allow_html=True)

st.write("")

page = st.radio(
    "Navigation",
    [
        "Overview",
        "Analytics",
        "Transactions"
    ],
    horizontal=True,
    label_visibility="collapsed"
)


# =========================================================
# 11. OVERVIEW
# =========================================================

if page == "Overview":

    # HERO - FIXED HTML INDENTATION

    st.markdown(
        f"""
<div class="hero">
    <div class="hero-label">
        PERFORMANCE OVERVIEW
    </div>
    <div class="hero-heading">
        Your business at a glance.
    </div>
    <div class="hero-description">
        Reporting period: {period_text}<br>
        {number(len(filtered))} transaction records selected
    </div>
</div>
        """,
        unsafe_allow_html=True
    )

    section(
        "Performance summary",
        "Key indicators based on the selected transaction data."
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Revenue", rupiah(revenue))
    col2.metric("Total Transactions", number(transactions))
    col3.metric("Unique Customers", number(customers))

    col4, col5, col6 = st.columns(3)
    col4.metric("Average Transaction", rupiah(average))
    col5.metric("Units Sold", number(units))
    col6.metric("Highest Transaction", rupiah(highest))

    # REVENUE TREND

    section(
        "Revenue performance",
        "Monthly revenue movement throughout the selected period."
    )

    monthly = (
        filtered
        .set_index("tanggal")
        .resample("MS")["total_penjualan"]
        .sum()
        .reset_index()
    )

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=monthly["tanggal"],
            y=monthly["total_penjualan"],
            mode="lines+markers",
            name="Revenue",
            line=dict(
                color=GREEN,
                width=3,
                shape="spline"
            ),
            marker=dict(
                color=SAGE,
                size=8
            ),
            fill="tozeroy",
            fillcolor="rgba(145,169,139,0.15)",
            hovertemplate=(
                "%{x|%B %Y}<br>"
                "Revenue: Rp %{y:,.0f}"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Revenue"
    )

    plot_chart(fig, 370)

    # CATEGORY

    section(
        "Sales by category",
        "Revenue contribution from each product category."
    )

    category_data = (
        filtered
        .groupby("kategori", as_index=False)
        ["total_penjualan"]
        .sum()
        .sort_values(
            "total_penjualan",
            ascending=True
        )
    )

    fig = px.bar(
        category_data,
        x="total_penjualan",
        y="kategori",
        orientation="h",
        text="total_penjualan",
        color_discrete_sequence=[GREEN]
    )

    fig.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="inside",
        insidetextanchor="end",
        textfont=dict(color="#FFFFFF")
    )

    fig.update_layout(
        xaxis_title="Revenue",
        yaxis_title=""
    )

    plot_chart(fig, 350)

    # REGION

    section(
        "Sales by region",
        "Compare sales revenue across different regions."
    )

    region_data = (
        filtered
        .groupby("wilayah", as_index=False)
        ["total_penjualan"]
        .sum()
        .sort_values(
            "total_penjualan",
            ascending=True
        )
    )

    fig = px.bar(
        region_data,
        x="total_penjualan",
        y="wilayah",
        orientation="h",
        text="total_penjualan",
        color_discrete_sequence=[SAGE]
    )

    fig.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="inside",
        insidetextanchor="end",
        textfont=dict(color=DARK)
    )

    fig.update_layout(
        xaxis_title="Revenue",
        yaxis_title=""
    )

    plot_chart(fig, 350)

    # CHANNEL

    section(
        "Sales channel contribution",
        "Distribution of revenue across sales channels."
    )

    channel_data = (
        filtered
        .groupby("kanal", as_index=False)
        ["total_penjualan"]
        .sum()
    )

    fig = px.pie(
        channel_data,
        names="kanal",
        values="total_penjualan",
        hole=0.62,
        color_discrete_sequence=PALETTE
    )

    fig.update_traces(
        textposition="outside",
        textinfo="percent+label",
        textfont=dict(
            size=12,
            color="#35483C"
        )
    )

    plot_chart(fig, 390)

    # BUSINESS INSIGHTS

    section(
        "Business insights",
        "Leading performers from the current dataset."
    )

    insights = [
        (
            "Top category",
            filtered.groupby("kategori")
            ["total_penjualan"].sum().idxmax()
        ),
        (
            "Top region",
            filtered.groupby("wilayah")
            ["total_penjualan"].sum().idxmax()
        ),
        (
            "Top channel",
            filtered.groupby("kanal")
            ["total_penjualan"].sum().idxmax()
        ),
        (
            "Top product",
            filtered.groupby("produk")
            ["total_penjualan"].sum().idxmax()
        )
    ]

    for label, value in insights:

        st.markdown(
            f"**{label}**"
        )

        st.markdown(
            f"""
            <div style="
                background:#FFFFFF;
                border:1px solid #E5EAE2;
                border-left:4px solid #426B50;
                border-radius:7px;
                padding:15px 18px;
                margin-bottom:12px;
                color:#203B30;
                font-weight:700;
                overflow-wrap:anywhere;
            ">
                {value}
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# 12. ANALYTICS
# =========================================================

elif page == "Analytics":

    section(
        "Sales analytics",
        "Explore detailed performance across products, regions, and channels."
    )

    # CATEGORY

    section(
        "Category performance",
        "Revenue generated by each product category."
    )

    category_data = (
        filtered
        .groupby("kategori", as_index=False)
        ["total_penjualan"]
        .sum()
        .sort_values(
            "total_penjualan",
            ascending=False
        )
    )

    fig = px.bar(
        category_data,
        x="kategori",
        y="total_penjualan",
        text="total_penjualan",
        color_discrete_sequence=[GREEN]
    )

    fig.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="outside",
        textfont=dict(color=DARK)
    )

    fig.update_layout(
        xaxis_title="Category",
        yaxis_title="Revenue"
    )

    plot_chart(fig, 370)

    # REGION

    section(
        "Regional performance",
        "Revenue comparison across sales regions."
    )

    region_data = (
        filtered
        .groupby("wilayah", as_index=False)
        ["total_penjualan"]
        .sum()
        .sort_values(
            "total_penjualan",
            ascending=True
        )
    )

    fig = px.bar(
        region_data,
        x="total_penjualan",
        y="wilayah",
        orientation="h",
        text="total_penjualan",
        color_discrete_sequence=[SAGE]
    )

    fig.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="inside",
        insidetextanchor="end",
        textfont=dict(color=DARK)
    )

    fig.update_layout(
        xaxis_title="Revenue",
        yaxis_title=""
    )

    plot_chart(fig, 370)

    # CHANNEL

    section(
        "Channel distribution",
        "Revenue distribution by sales channel."
    )

    channel_data = (
        filtered
        .groupby("kanal", as_index=False)
        ["total_penjualan"]
        .sum()
    )

    fig = px.pie(
        channel_data,
        names="kanal",
        values="total_penjualan",
        hole=0.6,
        color_discrete_sequence=PALETTE
    )

    fig.update_traces(
        textinfo="percent+label",
        textposition="outside",
        textfont=dict(color=DARK)
    )

    plot_chart(fig, 390)

    # PRODUCT ANALYSIS

    section(
        "Product analysis",
        "Identify products contributing the most revenue."
    )

    chosen_category = st.selectbox(
        "Choose product category",
        sorted(
            filtered["kategori"].unique()
        )
    )

    products = (
        filtered[
            filtered["kategori"] == chosen_category
        ]
        .groupby("produk", as_index=False)
        .agg(
            revenue=("total_penjualan", "sum"),
            units=("jumlah", "sum"),
            transactions=("transaction_id", "nunique")
        )
        .sort_values(
            "revenue",
            ascending=False
        )
    )

    top_products = products.head(10)

    fig = px.bar(
        top_products.sort_values("revenue"),
        x="revenue",
        y="produk",
        orientation="h",
        text="revenue",
        color_discrete_sequence=[GREEN]
    )

    fig.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="inside",
        insidetextanchor="end",
        textfont=dict(color="#FFFFFF")
    )

    fig.update_layout(
        xaxis_title="Revenue",
        yaxis_title=""
    )

    plot_chart(fig, 390)

    st.markdown("#### Product ranking")

    ranking = top_products.copy()

    ranking.insert(
        0,
        "Rank",
        range(1, len(ranking) + 1)
    )

    ranking["revenue"] = (
        ranking["revenue"].apply(rupiah)
    )

    ranking["units"] = (
        ranking["units"].apply(number)
    )

    ranking["transactions"] = (
        ranking["transactions"].apply(number)
    )

    ranking.columns = [
        "Rank",
        "Product",
        "Revenue",
        "Units Sold",
        "Transactions"
    ]

    st.dataframe(
        ranking,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# 13. TRANSACTIONS
# =========================================================

elif page == "Transactions":

    section(
        "Transaction explorer",
        "Search, review, and export sales transaction records."
    )

    search = st.text_input(
        "Search transactions",
        placeholder=(
            "Search transaction ID, customer, product, "
            "category, or region..."
        )
    )

    display = filtered.copy()

    if search.strip():

        search_columns = [
            "transaction_id",
            "customer_id",
            "produk",
            "kategori",
            "wilayah",
            "kanal"
        ]

        mask = pd.Series(
            False,
            index=display.index
        )

        for col in search_columns:

            mask |= (
                display[col]
                .astype(str)
                .str.contains(
                    search.strip(),
                    case=False,
                    na=False,
                    regex=False
                )
            )

        display = display[mask]

    section(
        "Transaction summary",
        "Summary of the current transaction search."
    )

    t1, t2, t3 = st.columns(3)
    t1.metric("Records found", number(len(display)))
    t2.metric("Total revenue", rupiah(display["total_penjualan"].sum()))
    t3.metric("Units sold", number(display["jumlah"].sum()))

    section(
        "Transaction records",
        "Detailed transaction information."
    )

    table = display.copy()

    table["tanggal"] = (
        table["tanggal"].dt.strftime("%d-%m-%Y")
    )

    table["harga_satuan"] = (
        table["harga_satuan"].apply(rupiah)
    )

    table["total_penjualan"] = (
        table["total_penjualan"].apply(rupiah)
    )

    table["jumlah"] = (
        table["jumlah"].apply(number)
    )

    table["diskon"] = (
        table["diskon"].apply(
            lambda x: f"{x:.2f}"
        )
    )

    table.columns = [
        "Transaction ID",
        "Date",
        "Customer ID",
        "Product",
        "Category",
        "Region",
        "Channel",
        "Quantity",
        "Unit Price",
        "Discount",
        "Total Sales"
    ]

    st.dataframe(
        table,
        use_container_width=True,
        hide_index=True,
        height=480
    )

    st.caption(
        f"Displaying {number(len(display))} transaction records."
    )

    st.download_button(
        "Download transaction CSV",
        data=display.to_csv(
            index=False
        ).encode("utf-8-sig"),
        file_name="sales_transactions.csv",
        mime="text/csv",
        use_container_width=True
    )


# =========================================================
# 14. FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    <strong style="letter-spacing:1px;">
        SALES INTELLIGENCE
    </strong>
    <br>
    Business Intelligence Dashboard · Praktikum Big Data
    <br>
    Data-driven decisions start here.
</div>
""", unsafe_allow_html=True)

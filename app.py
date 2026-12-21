import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------------
# Бет параметрлері
# ---------------------------------------------------------
st.set_page_config(
    page_title="Sales Analytics",
    page_icon="📊",
    layout="wide"
)

# Тапсырма 19: Дизайн (CSS стильдері + түстер)
st.markdown(
    """
    <style>
    .main-title {
        background: linear-gradient(90deg, #6C3CE0, #00B4D8);
        color: white;
        padding: 18px 24px;
        border-radius: 14px;
        font-size: 32px;
        font-weight: 700;
        margin-bottom: 6px;
    }
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #DCD3FF;
        border-left: 6px solid #6C3CE0;
        border-radius: 12px;
        padding: 12px 16px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-title">📊 SALES ANALYTICS DASHBOARD</div>',
    unsafe_allow_html=True
)
st.caption("Интернет-дүкеннің сатылымдарын аналитикалық талдау")
st.divider()

# Диаграммалардың ортақ түстері (Тапсырма 19)
COLORS = ["#6C3CE0", "#00B4D8", "#FF7A59", "#2EC4B6", "#FFB703"]

# ---------------------------------------------------------
# Тапсырма 1: CSV файлды жүктеу
# ---------------------------------------------------------
uploaded_file = st.file_uploader(
    "📂 CSV файлын жүктеңіз",
    type=["csv"]
)

if uploaded_file is None:
    st.info("Жұмысты бастау үшін CSV файлын жүктеңіз.")
    st.write("Dashboard CSV файлындағы деректерді автоматты түрде талдайды.")
    st.stop()

df = pd.read_csv(uploaded_file)

# Деректерді тексеру
required_columns = ["date", "product", "category", "city", "quantity", "price"]
if not all(col in df.columns for col in required_columns):
    st.error("CSV файлында қажетті бағандар жоқ!")
    st.stop()

# Деректерді өңдеу (типтерді түрлендіру, бос мәндерді алып тастау)
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df = df.dropna(subset=required_columns)
df = df[(df["quantity"] >= 0) & (df["price"] >= 0)].copy()

if df.empty:
    st.warning("Талдауға жарамды деректер жоқ!")
    st.stop()

# Табыс = саны × бағасы
df["revenue"] = df["quantity"] * df["price"]

tab1, tab2 = st.tabs(["📋 Деректерді талдау (1–10)", "📈 Dashboard (11–20)"])

# =========================================================
# 1–10 ТАПСЫРМАЛАР
# =========================================================
with tab1:
    # Тапсырма 1: барлық ақпаратты шығару
    st.subheader("1. Файлдағы барлық деректер")
    st.dataframe(df)

    # Тапсырма 2: алғашқы 10 жол
    st.subheader("2. Алғашқы 10 жол")
    st.dataframe(df.head(10))

    # Тапсырма 3: бағандар атаулары
    st.subheader("3. Бағандар атаулары")
    st.write(list(df.columns))

    # Тапсырма 4: деректердің жалпы саны (жолдар саны)
    st.subheader("4. Деректердің жалпы саны")
    st.write(f"Кестеде **{len(df)}** жол бар.")

    # Тапсырма 5: тауарлардың жалпы саны
    st.subheader("5. Тауарлардың жалпы саны")
    st.write(f"Барлығы **{int(df['quantity'].sum())}** дана тауар сатылды.")

    # Тапсырма 6: ең қымбат тауар
    st.subheader("6. Ең қымбат тауар")
    most_expensive = df.loc[df["price"].idxmax()]
    st.write(f"**{most_expensive['product']}** — {most_expensive['price']:,.0f} ₸")

    # Тапсырма 7: ең арзан тауар
    st.subheader("7. Ең арзан тауар")
    cheapest = df.loc[df["price"].idxmin()]
    st.write(f"**{cheapest['product']}** — {cheapest['price']:,.0f} ₸")

    # Тапсырма 8: орташа баға
    st.subheader("8. Тауарлардың орташа бағасы")
    st.write(f"Орташа баға: **{df['price'].mean():,.0f} ₸**")

    # Тапсырма 9: бағасы 50 000 ₸-ден жоғары тауарлар
    st.subheader("9. Бағасы 50 000 ₸-ден жоғары тауарлар")
    st.dataframe(df[df["price"] > 50000])

    # Тапсырма 10: бағасы бойынша кему ретімен сұрыптау
    st.subheader("10. Бағасы бойынша кему ретімен сұрыптау")
    st.dataframe(df.sort_values(by="price", ascending=False))

# =========================================================
# 11–20 ТАПСЫРМАЛАР
# =========================================================
with tab2:
    st.sidebar.header("🔎 Сүзгі параметрлері")

    # Тапсырма 11: қала бойынша сүзгі
    cities = st.sidebar.multiselect(
        "Қаланы таңдаңыз",
        df["city"].unique(),
        default=df["city"].unique()
    )

    # Тапсырма 12: санат бойынша сүзгі
    categories = st.sidebar.multiselect(
        "Санатты таңдаңыз",
        df["category"].unique(),
        default=df["category"].unique()
    )

    filtered_df = df[
        (df["city"].isin(cities)) &
        (df["category"].isin(categories))
    ]

    if filtered_df.empty:
        st.warning("Таңдалған сүзгілер бойынша дерек жоқ!")
        st.stop()

    # Тапсырма 13 + 18: KPI көрсеткіштері (4 дана)
    total_revenue = filtered_df["revenue"].sum()
    total_quantity = filtered_df["quantity"].sum()
    total_orders = len(filtered_df)
    average_revenue = filtered_df["revenue"].mean()

    st.subheader("📈 Негізгі көрсеткіштер")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Жалпы табыс", f"{total_revenue:,.0f} ₸")       # Тапсырма 13
    col2.metric("Сатылған тауар", f"{total_quantity:,.0f}")
    col3.metric("Тапсырыс саны", total_orders)
    col4.metric("Орташа сатылым", f"{average_revenue:,.0f} ₸")

    st.divider()
    st.subheader("📊 Сатылым аналитикасы")
    left, right = st.columns(2)

    # Тапсырма 14: қалалар бойынша сатылым диаграммасы
    with left:
        city_data = filtered_df.groupby("city")["revenue"].sum().reset_index()
        fig1 = px.bar(
            city_data,
            x="city",
            y="revenue",
            color="city",
            color_discrete_sequence=COLORS,
            title="Қалалар бойынша сатылым",
            labels={"city": "Қала", "revenue": "Табыс (₸)"}
        )
        st.plotly_chart(fig1)

    # Тапсырма 15: санаттар бойынша дөңгелек диаграмма
    with right:
        category_data = filtered_df.groupby("category")["revenue"].sum().reset_index()
        fig2 = px.pie(
            category_data,
            names="category",
            values="revenue",
            title="Санаттар бойынша табыс",
            hole=0.4,
            color_discrete_sequence=COLORS
        )
        st.plotly_chart(fig2)

    # Тапсырма 16: күндер бойынша сатылым динамикасы
    st.subheader("📅 Сатылым динамикасы")
    daily_data = filtered_df.groupby("date")["revenue"].sum().reset_index()
    fig3 = px.line(
        daily_data,
        x="date",
        y="revenue",
        markers=True,
        title="Күндер бойынша табыс",
        labels={"date": "Күні", "revenue": "Табыс (₸)"},
        color_discrete_sequence=COLORS
    )
    st.plotly_chart(fig3)

    # Тапсырма 17: ең көп сатылған тауар (саны бойынша)
    st.subheader("🏆 Ең көп сатылған тауар")
    product_qty = filtered_df.groupby("product")["quantity"].sum()
    st.success(f"{product_qty.idxmax()} — {int(product_qty.max())} дана")

    # Толық деректер кестесі
    st.subheader("📋 Сүзілген деректер кестесі")
    st.dataframe(filtered_df)

    # Тапсырма 20: нәтижені CSV ретінде жүктеп алу
    csv = filtered_df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="⬇️ Талдау нәтижесін жүктеу",
        data=csv,
        file_name="sales_analysis.csv",
        mime="text/csv"
    )

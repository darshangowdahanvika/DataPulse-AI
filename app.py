import os
from dotenv import load_dotenv

load_dotenv()
import streamlit as st
import psycopg2
import pandas as pd

# PAGE CONFIGURATION
st.set_page_config(
    page_title="DataPulse",
    page_icon="📊",
    layout="wide"
)

# DASHBOARD TITLE
st.title("📊 DataPulse - Business Analytics Platform")

# SIDEBAR NAVIGATION
st.sidebar.title("📊 DataPulse")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "About Project"]
)


# DASHBOARD PAGE
if page == "Dashboard":

    st.header("Business Overview")

    # DATABASE CONNECTION
    connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)

    st.success("PostgreSQL Connected Successfully!")

    cursor = connection.cursor()

    # TOTAL REVENUE
    cursor.execute("""
        SELECT SUM(price * quantity)
        FROM sales
    """)
    total_revenue = cursor.fetchone()[0]

    # TOTAL PROFIT
    cursor.execute("""
        SELECT SUM((price - cost) * quantity)
        FROM sales
    """)
    total_profit = cursor.fetchone()[0]

    # TOTAL QUANTITY
    cursor.execute("""
        SELECT SUM(quantity)
        FROM sales
    """)
    total_quantity = cursor.fetchone()[0]

    # KPI CARDS
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Revenue",
        f"₹{total_revenue:,.2f}"
    )

    col2.metric(
        "Total Profit",
        f"₹{total_profit:,.2f}"
    )

    col3.metric(
        "Quantity Sold",
        total_quantity
    )

    # PRODUCT REVENUE ANALYSIS
    st.subheader("Product Revenue Analysis")

    cursor.execute("""
        SELECT product, price * quantity AS revenue
        FROM sales
    """)

    records = cursor.fetchall()

    products = [row[0] for row in records]
    revenues = [float(row[1]) for row in records]

    chart_data = {
        "Product": products,
        "Revenue": revenues
    }

    st.bar_chart(
        chart_data,
        x="Product",
        y="Revenue"
    )

    # PRODUCT PROFIT ANALYSIS
    st.subheader("Product Profit Analysis")

    cursor.execute("""
        SELECT
            product,
            (price - cost) * quantity AS profit
        FROM sales
    """)

    profit_records = cursor.fetchall()

    profit_products = [row[0] for row in profit_records]
    profits = [float(row[1]) for row in profit_records]

    profit_chart_data = {
        "Product": profit_products,
        "Profit": profits
    }

    st.bar_chart(
        profit_chart_data,
        x="Product",
        y="Profit"
    )

    # PRODUCT FILTER
    st.subheader("Filter Products")

    product_list = ["All"] + products

    selected_product = st.selectbox(
        "Select a Product",
        product_list
    )

    # PRODUCT DETAILS TABLE
    st.subheader("Product Details")

    cursor.execute("""
        SELECT
            product,
            price,
            cost,
            quantity,
            price * quantity AS revenue,
            (price - cost) * quantity AS profit
        FROM sales
        ORDER BY revenue DESC
    """)

    product_records = cursor.fetchall()

    # APPLY PRODUCT FILTER
    if selected_product != "All":
        product_records = [
            row for row in product_records
            if row[0] == selected_product
        ]

    # CONVERT DATA INTO PANDAS DATAFRAME
    df = pd.DataFrame(
        product_records,
        columns=[
            "Product",
            "Price",
            "Cost",
            "Quantity",
            "Revenue",
            "Profit"
        ]
    )

    # DISPLAY PRODUCT TABLE
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # DOWNLOAD CSV REPORT
    st.subheader("Download Business Report")

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download CSV Report",
        data=csv_data,
        file_name="datapulse_business_report.csv",
        mime="text/csv"
    )

    # CLOSE DATABASE
    cursor.close()
    connection.close()

    st.success("DataPulse Dashboard Loaded Successfully!")


# ABOUT PROJECT PAGE
elif page == "About Project":

    st.title("About DataPulse")

    st.write("""
    DataPulse is an Intelligent Business Analytics Platform.

    ### Technologies Used

    - Python
    - PostgreSQL
    - SQL
    - Pandas
    - Streamlit
    - Data Analytics

    ### Project Features

    - Sales Data Analysis
    - Revenue Analysis
    - Profit Analysis
    - Product Filtering
    - Interactive Dashboard
    - CSV Report Download
    """)

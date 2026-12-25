
import streamlit as st
import pandas as pd
from db_config import connect_database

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
    try:
        connection = connect_database()
        st.success("PostgreSQL Connected Successfully!")

    except Exception as error:
        st.error("Unable to connect to PostgreSQL.")
        st.code(str(error))
        st.stop()

    try:
        cursor = connection.cursor()

        # TOTAL REVENUE
        cursor.execute("""
            SELECT COALESCE(SUM(price * quantity), 0)
            FROM sales
        """)
        total_revenue = cursor.fetchone()[0]

        # TOTAL PROFIT
        cursor.execute("""
            SELECT COALESCE(SUM((price - cost) * quantity), 0)
            FROM sales
        """)
        total_profit = cursor.fetchone()[0]

        # TOTAL QUANTITY
        cursor.execute("""
            SELECT COALESCE(SUM(quantity), 0)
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
            SELECT
                product,
                SUM(price * quantity) AS revenue
            FROM sales
            GROUP BY product
            ORDER BY revenue DESC
        """)

        records = cursor.fetchall()

        revenue_df = pd.DataFrame(
            records,
            columns=["Product", "Revenue"]
        )

        if not revenue_df.empty:
            st.bar_chart(
                revenue_df,
                x="Product",
                y="Revenue"
            )
        else:
            st.info("No sales data available.")

        # PRODUCT PROFIT ANALYSIS
        st.subheader("Product Profit Analysis")

        cursor.execute("""
            SELECT
                product,
                SUM((price - cost) * quantity) AS profit
            FROM sales
            GROUP BY product
            ORDER BY profit DESC
        """)

        profit_records = cursor.fetchall()

        profit_df = pd.DataFrame(
            profit_records,
            columns=["Product", "Profit"]
        )

        if not profit_df.empty:
            st.bar_chart(
                profit_df,
                x="Product",
                y="Profit"
            )
        else:
            st.info("No profit data available.")

        # PRODUCT FILTER
        st.subheader("Filter Products")

        cursor.execute("""
            SELECT DISTINCT product
            FROM sales
            ORDER BY product
        """)

        products = [row[0] for row in cursor.fetchall()]

        product_list = ["All"] + products

        selected_product = st.selectbox(
            "Select a Product",
            product_list
        )

        # PRODUCT DETAILS TABLE
        st.subheader("Product Details")

        query = """
            SELECT
                product,
                price,
                cost,
                quantity,
                price * quantity AS revenue,
                (price - cost) * quantity AS profit
            FROM sales
        """

        if selected_product != "All":
            cursor.execute(
                query + " WHERE product = %s ORDER BY revenue DESC",
                (selected_product,)
            )
        else:
            cursor.execute(query + " ORDER BY revenue DESC")

        product_records = cursor.fetchall()

        # CONVERT DATA INTO DATAFRAME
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

    except Exception as error:
        st.error("Unable to load dashboard data.")
        st.exception(error)

    finally:
        if "cursor" in locals():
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

import streamlit as st
import pandas as pd
import pyodbc
import matplotlib.pyplot as plt

# Connect to SQL Server
conn = pyodbc.connect(
    'DRIVER={SQL Server};'
    'SERVER=JENS\SQLEXPRESS;'
    'DATABASE=RetailDB;'
    'Trusted_Connection=yes;'
)

st.title("📊 Retail Data Dashboard")

# Dropdown menu
option = st.selectbox("Choose Analysis", [
    "Total Revenue",
    "Top Products",
    "Revenue by Country"
])

# Queries
if option == "Total Revenue":
    query = "SELECT SUM(Quantity * UnitPrice) AS Revenue FROM retail"
    df = pd.read_sql(query, conn)
    st.write(df)

elif option == "Top Products":
    query = """
    SELECT TOP 10 Description, SUM(Quantity) AS Total
    FROM retail
    GROUP BY Description
    ORDER BY Total DESC
    """
    df = pd.read_sql(query, conn)
    st.write(df)

    plt.bar(df["Description"], df["Total"])
    plt.xticks(rotation=90)
    st.pyplot(plt)

elif option == "Revenue by Country":
    query = """
    SELECT Country, SUM(Quantity * UnitPrice) AS Revenue
    FROM retail
    GROUP BY Country
    ORDER BY Revenue DESC
    """
    df = pd.read_sql(query, conn)
    st.write(df)

    plt.bar(df["Country"], df["Revenue"])
    plt.xticks(rotation=90)
    st.pyplot(plt)

conn.close()
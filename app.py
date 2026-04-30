import streamlit as st
import pandas as pd
import sqlite3

df = pd.read_csv("sales.csv")

conn = sqlite3.connect("sales.db")
df.to_sql("sales", conn, if_exists="replace", index=False)

st.title("Sales Dashboard")

st.subheader("Total Revenue")
st.write(df["Sales"].sum())

st.subheader("Product Sales")
st.bar_chart(df.groupby("Product")["Sales"].sum())

st.subheader("Region Sales")
st.bar_chart(df.groupby("Region")["Sales"].sum())

query = "SELECT * FROM sales ORDER BY Sales DESC LIMIT 5"
result = pd.read_sql(query, conn)

st.subheader("Top Records")
st.dataframe(result)
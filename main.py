

import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(page_title="Sales Analysis Dashboard",page_icon="📊",layout="wide")
st.title("Sales Analysis Dashboard")
st.caption("Monitor sales performance, product trends and daily revenue.")
st.sidebar.title("Filters")

data=pd.read_csv("sales_data.csv")

#st.dataframe(data)
data["Date"] = pd.to_datetime(data["Date"]).dt.date
start_date, end_date = st.sidebar.date_input("Select Date Range",value=(data["Date"].min(), data["Date"].max()))
regions=data["Region"].unique()
selected_region = st.sidebar.selectbox(
    "Select Region",
    sorted(data["Region"].unique()),
    index=None,
    placeholder="Choose a region..."
)
product=data["Product"].unique()
selected_product = st.sidebar.selectbox(
    "Select Product",
    sorted(data["Product"].unique()),
    index=None,
    placeholder="Choose a product..."
)
#st.write("selected_region", selected_region)
#if data[regions]==selected_region:
filtered_data=data[(data["Region"]==selected_region)
                   & (data["Date"]>=start_date)&
                   (data["Date"] <=end_date)&
                   (data["Product"]==selected_product)
]
#& (data["Product"]==selected_region2)

region_date_data = data[
    (data["Region"] == selected_region) &
    (data["Date"] >= start_date) &
    (data["Date"] <= end_date)
]
chart1,chart2=st.columns(2)
with chart1:
    st.subheader("Product-wise Sales")
    product_sales = region_date_data.groupby("Product", as_index=False)["Sales"].sum()

    bar_chart = alt.Chart(product_sales).mark_bar(
        color="#8B7CF6"
    ).encode(
        x="Product:N",
        y="Sales:Q"
    ).properties(
        background="white",
        title="Product-wise Sales"
    ).configure_axis(
    labelColor="black",
    titleColor="black"
    ).configure_title(color="black")

    st.altair_chart(bar_chart, use_container_width=True)
with chart2:
    st.subheader("Daily Sales Trend")
    daily_sales = region_date_data.groupby("Date", as_index=False)["Sales"].sum()

    line_chart = alt.Chart(daily_sales).mark_line(
        color="#8B7CF6",
        point=True
    ).encode(
        x="Date:T",
        y="Sales:Q"
    ).properties(
        background="white"
    ).configure_axis(
        labelColor="black",
        titleColor="black"
    ).configure_title(color="black")

    st.altair_chart(line_chart, use_container_width=True)



if selected_region is None or selected_product is None:

    st.info("Please select both a Region and a Product from the sidebar to view the Sales Dashboard")
else:
    st.subheader("Filtered Sales Records")
    st.dataframe(filtered_data, use_container_width=True, hide_index=True)
    highest_sales = filtered_data["Sales"].max()
    total_sales = filtered_data["Sales"].sum()
    with st.container():
        col1,col2,col3,col4=st.columns(4)
        with col1:
           st.metric("Total Sales", f"₹{total_sales:,.0f}")
        with col2:
           avg_sales = total_sales / len(filtered_data)
           st.metric("Average Sales", f"₹{avg_sales:,.0f}")
        with col3:
           st.metric("Transactions",filtered_data["Product"].count() )
        with col4:
           st.metric("highest transaction", f"₹{highest_sales:,.0f}")
    st.subheader('SALES BAR CHART')
    sales_bar = alt.Chart(filtered_data).mark_bar(
        color="#8B7CF6"
    ).encode(
        x="Product:N",
        y="Sales:Q"
    ).properties(
        background="white"
    ).configure_axis(
        labelColor="black",
        titleColor="black"
    ).configure_title(
        color="black"
    )

    st.altair_chart(sales_bar, use_container_width=True)

    csv_file=filtered_data.to_csv(index=False)
    st.download_button(
        label="📥 Download Filtered Sales Data",
        data=csv_file,
        file_name="filtered_sales_data.csv",
        mime="text/csv",
        use_container_width=True
    )
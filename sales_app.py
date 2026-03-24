import streamlit as st
import pandas as pd
#TITLE
st.title("Sales showcase")
st.subheader("Simple sales summary app")
# Create Dataframe 
data = { "Product": ["Laptop","Mobile","Earpods","Tablet","Charger"],
        "Category": ["Electronics","Electronics","Accessories","Electronics","Accessories"],
        "Sales": [60000,35000,7000,30000,1500]
    }
df = pd.DataFrame(data)
#Filter
category = st.sidebar.selectbox("Select Category",df["Category"].unique())
#Filter data
filtered_df = df[df["Category"]== category]
#Table
st.dataframe(filtered_df)
#chart
st.line_chart(filtered_df["Sales"])
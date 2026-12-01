from prometheus_client import Summary
import streamlit as st
import pandas as pd


st.set_page_config(page_title="GIS Dashboard", page_icon=":smiley:", layout="wide")
st.title("🌍GIS DATA EXPLORER")

st.write("Welcome to to our GIS Data Explorer! This app allows you to visualize and analyze geospatial data interactively. Use the sidebar to select different datasets and customize your visualizations.")
st.caption("Explore spatial data, visualization, and statistics.")


data = {
    "District": ["District A", "District B", "District C", "District D", "District E"],
    "Population": [100000, 200000, 150000, 300000, 250000],
    "Urbanization": [50, 75, 60, 90, 80],
    "Forest_Coverage": [10, 15, 12, 8, 20]
}
df = pd.DataFrame(data)

#sidebar
st.sidebar.title("Dashboard controls")

district  = st.sidebar.selectbox("Select a District", df["District"])
pop_value = st.sidebar.slider("Select Population Range", min_value=0, max_value=300000, value=50000, step=10000)
show_data = st.sidebar.checkbox("Show Data Table")

st.header(f"Summary of Selected District: {district}")


col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Districts", len(df))
col2.metric("Total Population", f"{df['Population'].sum():,}")
col3.metric("Avg Urban Population", f"{df['Urbanization'].mean():.1f}%")
col4.metric("Avg Forest Coverage", f"{df['Forest_Coverage'].mean():.1f}%")


#filter data for selected districts
selected_district_data = df[df["District"] == district]

st.subheader(f"Details for {district}")
st.write(selected_district_data)




st.header("Data Visualization")

chart_col1, chart_col2 = st.columns(2)
with chart_col1:
    st.subheader("Population by District")
    st.bar_chart(
        df, 
        x="District",
        y="Population"
    )

with chart_col2:
    st.subheader("Forest Coverage by District")
    st.bar_chart(
        df, 
        x="District",
        y="Forest_Coverage"
    )



#flter data 

st.header("Filtered Data Based on Population Range")
filtered_data = df[df["Population"] > pop_value]

st.write(f"Data for districts with population greater than {pop_value}:")
st.dataframe(filtered_data, use_container_width=True)

if show_data:
    st.header("Raw Data Table")
    st.dataframe(df, use_container_width=True)

# st.header("Header Example")
# st.subheader("Subheader Example")

# st.text("This is a text example.")


# st.write("This is a simple Streamlit app.")
# st.write(100)
# st.write([1, 2, 3, 4, 5])
# st.write({"name": "John", "age": 30})

# st.markdown("This is a **Markdown** example.")      
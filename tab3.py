import streamlit as st

def render(macro_df=None, sectors_df=None, regions_df=None):
    st.header("Bài 3: Ưu tiên Ngành")
    st.write("Placeholder for Bài 3: implement sector prioritization here.")
    if sectors_df is not None:
        st.write(sectors_df.head())

import streamlit as st

def render(macro_df=None, sectors_df=None, regions_df=None):
    st.header("Bài 4: Quy hoạch Ngành-Vùng")
    st.write("Placeholder for Bài 4: implement regional-sector planning here.")
    if regions_df is not None:
        st.write(regions_df.head())

import streamlit as st
import pandas as pd
from numpy.random import default_rng as rng
st.title("Not always hello world!")

with st.sidebar:
    st.header("not talking about app at all")
    st.write("the guy asked me to write this")
df = pd.DataFrame(rng(0).standard_normal((20, 3)), columns=["a", "b", "c"])
st.area_chart(df)


# column markdown header and chart

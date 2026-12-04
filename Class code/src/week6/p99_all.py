import streamlit as st

from week6.p01_sunburst import sunbu
from week6.p02_animated_bubbles import anim
from week6.p03_3d_strategy import thrid




def main():

    st.set_page_config(layout="wide")
    st.title("NovaTel Dashboard")


    # st.plotly_chart(sunbu())
    # st.plotly_chart(anim())
    # st.plotly_chart(thrid())


    # charts = {
    #     "Financial Analysis": sunbu,
    #     "Network Performance": anim,
    #     "Strategy Simulation": thrid
    # }

    # selected = st.sidebar.radio(
    #     "Select Analysis",
    #     list(charts.keys())
    # )

    # st.plotly_chart(charts[selected]())



    col1, col2 = st.columns(2)

    col1.plotly_chart(sunbu())
    col2.plotly_chart(anim())

    st.plotly_chart(thrid())




import subprocess
import sys


if __name__ == "__main__":
    if st.runtime.exists():
        main()
    else:
        subprocess.run(  [   sys.executable, "-m",  "streamlit",  "run",    __file__,   ],       check=False,  )

 
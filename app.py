import streamlit as st 
from pathlib import Path
logo=""" <svg xmlns="http://www.w3.org/2000/svg" width="170" height="48" viewBox="0 0 170 48">
<rect width="48" height="48" rx="11" fill="#0B5FA5"/>
<rect x="10" y="27" width="7" height="12"  fill="white"/>
<rect x="20" y="19" width="7" height="20" fill="white"/>
<rect x="31" y="10" width="7" height="29"  fill="#5FD3A6"/>
<text x="60" y="35" font-family="Arial" font-size="32" font-weight="bold"
 fill="#0B5FA5">CalSP</text> </svg>"""
st.logo(logo,size="large")
css=Path("styles.css")
st.html(css)
page1=st.Page("interface/mes_pages/page_univarie.py",title="Analyse univariée")
page2=st.Page("interface/mes_pages/page_bivarie.py",title="Analyse bivariée")
page3=st.Page("interface/mes_pages/page_probabilite.py",title="Analyse probabiliste")
navigation=st.navigation([page1,page2,page3])
navigation.run()
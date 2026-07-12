"""
=========================================================
DASHBOARD STYLE SHEET
=========================================================
"""

from turtle import st


def load_css():

    st.markdown("""

<style>

/* =====================================================
BACKGROUND
===================================================== */

.stApp{

background-color:#F4F8FB;

}

/* =====================================================
TITLE
===================================================== */

.main-title{

font-size:42px;

font-weight:bold;

color:#1B5E20;

text-align:center;

padding:10px;

}

/* =====================================================
SUBTITLE
===================================================== */

.sub-title{

font-size:20px;

text-align:center;

color:#616161;

margin-bottom:30px;

}

/* =====================================================
CARD
===================================================== */

.metric-card{

background:white;

padding:20px;

border-radius:18px;

box-shadow:0px 4px 12px rgba(0,0,0,.12);

text-align:center;

margin-bottom:20px;

}

/* =====================================================
CARD TITLE
===================================================== */

.metric-title{

font-size:18px;

font-weight:bold;

color:#616161;

}

/* =====================================================
CARD VALUE
===================================================== */

.metric-value{

font-size:36px;

font-weight:bold;

color:#2E7D32;

}

/* =====================================================
SIDEBAR
===================================================== */

[data-testid="stSidebar"]{

background:#1B5E20;

}

/* Sidebar Text */

[data-testid="stSidebar"] *{

color:white;

}

/* =====================================================
BUTTON
===================================================== */

.stButton>button{

background:#2E7D32;

color:white;

border-radius:10px;

height:45px;

width:100%;

font-size:16px;

}

/* =====================================================
TABLE
===================================================== */

table{

border-radius:10px;

}

/* =====================================================
FOOTER
===================================================== */

.footer{

text-align:center;

font-size:15px;

color:gray;

margin-top:40px;

}

</style>

""", unsafe_allow_html=True)
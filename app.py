import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import hashlib
from model import ROOT,FILES,LAUNCH,load,economics,experiment

st.set_page_config(page_title="Zippto · Night Owl",page_icon="🌙",layout="wide")
st.markdown("""<style>

[data-testid=stMain]{background:#f3f6fb;color:#172847}
.block-container{padding:4rem 3% 5rem;max-width:1580px}
[data-testid=stSidebar]{background:#fff;color:#172847;border-right:1px solid #dae3ef}
[data-testid=stSidebarUserContent]{padding:1.4rem 1rem}
.st-key-navigation [role=radiogroup]{gap:3px}
.st-key-navigation label[data-baseweb=radio]{width:100%;padding:7px 10px;border-radius:9px;margin:0;align-items:center;counter-increment:nav}
.st-key-navigation [role=radiogroup]{counter-reset:nav}
.st-key-navigation label[data-baseweb=radio]:before{content:counter(nav,decimal-leading-zero);font-size:11px;font-weight:700;color:#667999}
.st-key-navigation label[data-baseweb=radio]>div:first-child{position:absolute;opacity:0}
.st-key-navigation label:hover,.st-key-navigation label:has(input:checked){background:#e0f5f2;color:#06685f}
.st-key-navigation label:has(input:checked) p{font-weight:700}
.st-key-navigation label:focus-within{outline:2px solid #18877d}
.brand{font-size:21px;font-weight:800;letter-spacing:-.7px;padding:8px 4px}
.brand span{font-weight:500;color:#617391;font-size:15px}
.banner{background:radial-gradient(circle at 91% 140%,#354580 0 14%,transparent 14.3%),linear-gradient(110deg,#112641,#203463);padding:18px 23px;border-radius:15px;color:white;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px}
.banner small{color:#83e0d3;font-weight:700;letter-spacing:2px;font-size:10px}
.banner h1{font-size:28px;color:white;padding:3px 0;letter-spacing:-.7px}
.banner span{font-size:13px;color:#e3ebff}
[data-testid=stPlotlyChart],.tile{background:white;border:1px solid #dde5ef;border-radius:14px;box-shadow:0 3px 9px #17315a06}
.tile{padding:14px 16px;border-top:3px solid var(--accent);min-height:96px}
.tile b{display:block;font-size:clamp(20px,2vw,30px);letter-spacing:-.7px;line-height:1.4;overflow-wrap:anywhere;font-variant-numeric:tabular-nums}
.tile span{color:#50617b;font-size:13px;font-weight:600}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(180px,100%),1fr));gap:12px}
.note{padding:12px 16px;border-left:4px solid #6657c9;background:#eeecff;border-radius:8px;color:#332d69;font-size:14px}
[data-testid=stDownloadButton] button{background:#086d65;color:white;border:0}
@media(max-width:760px){.tiles{grid-template-columns:1fr 1fr;gap:8px}.tile{padding:10px;min-height:82px}.banner{padding:14px}.banner h1{font-size:23px}.block-container{padding-inline:12px}}
@media(prefers-color-scheme:dark){[data-testid=stMain],[data-testid=stSidebar]{background:var(--background-color);color:var(--text-color)}.tile,.brand,.st-key-navigation label:has(input:checked){color:#172847}.brand{background:white;border-radius:10px}}

import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(page_title="FOOD BUS", page_icon="🚌", layout="wide")

# ---------- FOOD BUS LOOK & FEEL ----------
st.markdown("""
<style>
/* Royal Indian visual identity: ivory, deep emerald, marigold, ruby and antique gold */
.stApp { background:linear-gradient(145deg,#fff9ed 0%,#f8edda 48%,#f5e5cf 100%); }
.block-container { max-width:1200px; padding-top:1.4rem; }
h1,h2,h3 { color:#713b2d; }
.food-title { color:#713b2d !important; font-weight:800; text-align:center; }
.food-price { color:#176044; font-weight:800; font-size:1.15rem; }
div.stButton > button { background:#176044; color:#fff8e9; border:1px solid #c99a42; border-radius:12px; font-weight:700; min-height:2.55rem; }
div.stButton > button:hover { background:#a84436; color:#fff8e9; border:1px solid #e4bd68; }
div[data-testid="stVerticalBlockBorderWrapper"] { border-color:#c99a42 !important; background:#fffdf7 !important; box-shadow:0 4px 16px rgba(91,51,29,.09) !important; }
div[data-testid="stVerticalBlockBorderWrapper"] {
 background:#fff; border-radius:18px; border:3px solid #d8b36a; padding:14px;
 box-shadow:0 3px 12px rgba(30,80,45,.07);
}
div[data-testid="stTextInput"] input { border-radius:12px; }
.hero {
  position:relative;
  display:flex;
  flex-direction:column;
  align-items:center;
  justify-content:center;
  box-sizing:border-box;
  width:100%;
  min-height:168px;
  overflow:visible;
  background:linear-gradient(115deg,#7d302d 0%,#176044 48%,#a8752b 100%);
  padding:34px 22px 30px;
  border:3px double #e7c779;
  outline:1px solid rgba(255,255,255,.55);
  outline-offset:-9px;
  border-radius:20px;
  color:white;
  margin:0 0 18px 0;
  box-shadow:0 5px 18px rgba(13,75,40,.16);
}
.hero::before, .hero::after {
  position:absolute;
  color:#f5d98f;
  font-size:23px;
  line-height:1;
  pointer-events:none;
}
.hero::before { content:"❖  ✦  ❖"; top:12px; left:20px; letter-spacing:5px; }
.hero::after { content:"❖  ✦  ❖"; bottom:12px; right:20px; letter-spacing:5px; }
.hero h1 {
  color:#fff !important;
  display:block;
  width:100%;
  max-width:100%;
  box-sizing:border-box;
  margin:8px 0 6px 0 !important;
  padding:0 4px;
  font-size:clamp(1.9rem,4vw,3rem) !important;
  line-height:1.15 !important;
  font-weight:900 !important;
  letter-spacing:1.5px;
  white-space:normal !important;
  overflow:visible !important;
  overflow-wrap:normal;
  text-align:center;
  text-shadow:0 2px 3px rgba(0,0,0,.18);
}
.hero p {
  color:#f7f2df !important;
  margin:0 0 8px 0 !important;
  text-align:center;
  font-size:1rem;
  letter-spacing:.3px;
}
@media (max-width: 480px) {
  .hero { min-height:132px; padding:25px 14px; border-radius:16px; }
  .hero::before { top:9px; left:12px; font-size:17px; }
  .hero::after { bottom:9px; right:12px; font-size:17px; }
  .hero h1 { font-size:clamp(1.8rem,9vw,2.5rem) !important; letter-spacing:1px; }
  .hero p { font-size:.85rem; }
}
.ad-strip { overflow:hidden; white-space:nowrap; background:#fff4d6; border:2px solid #bd8731; border-radius:14px; padding:11px 0; margin:0 0 20px 0; color:#155b34; font-weight:800; }
.ad-strip span { display:inline-block; padding-left:100%; animation:adscroll 27s linear infinite; }
@keyframes adscroll { from { transform:translateX(0); } to { transform:translateX(-100%); } }
.search-hint { color:#176b3a; font-weight:800; margin:4px 0 8px 2px; }
.search-rotate { display:inline-flex; flex-direction:column; vertical-align:bottom; height:1.5em; overflow:hidden; color:#e83e8c; }
.search-rotate span { display:block; height:1.5em; line-height:1.5em; }
 .food-photo-slot { width:154px; height:154px; margin:12px auto 18px; border-radius:50%; background:radial-gradient(circle,#fffaf0 0 55%,#d9a441 56% 59%,#9b3e35 60% 63%,#176044 64% 68%,#fff2d6 69% 100%); display:flex; align-items:center; justify-content:center; font-size:4rem; box-shadow:0 4px 14px rgba(0,0,0,.12); }
/* Compact, horizontally scrollable food categories */
.st-key-category_filter { margin:4px 0 14px 0; }
.st-key-category_filter [data-testid="stHorizontalBlock"] {
  display:flex !important;
  flex-wrap:nowrap !important;
  gap:7px !important;
  overflow-x:auto !important;
  overflow-y:hidden !important;
  padding:3px 2px 9px 2px !important;
  scrollbar-width:thin;
}
.st-key-category_filter [data-testid="column"] {
  flex:0 0 auto !important;
  width:auto !important;
  min-width:max-content !important;
}
.st-key-category_filter div.stButton > button {
  min-height:36px !important;
  padding:5px 13px !important;
  border-radius:18px !important;
  white-space:nowrap !important;
  font-size:13px !important;
}
/* Single-line Zomato-inspired category rail */
.st-key-menu_category_radio { width:100%; margin:6px 0 16px !important; }
.st-key-menu_category_radio [role="radiogroup"] {
  display:flex !important;
  flex-wrap:nowrap !important;
  align-items:center !important;
  justify-content:flex-start !important;
  gap:8px !important;
  width:100% !important;
  overflow-x:auto !important;
  overflow-y:hidden !important;
  white-space:nowrap !important;
  padding:5px 2px 12px !important;
  scrollbar-width:thin;
}
.st-key-menu_category_radio [role="radiogroup"] > label {
  flex:0 0 auto !important;
  width:auto !important;
  min-width:max-content !important;
  white-space:nowrap !important;
  display:flex !important;
  align-items:center !important;
  padding:7px 15px !important;
  margin:0 !important;
  border:1px solid #d8e3dc !important;
  border-radius:22px !important;
  background:#fff !important;
  color:#26352c !important;
  font-size:13px !important;
  line-height:1.2 !important;
}
.st-key-menu_category_radio [role="radiogroup"] > label p {
  white-space:nowrap !important;
  margin:0 !important;
}
.st-key-menu_category_radio [role="radiogroup"] > label:has(input:checked) {
  background:#176b3a !important;
  border-color:#176b3a !important;
  color:#fff !important;
}
.st-key-menu_category_radio [role="radiogroup"] > label:has(input:checked) p {
  color:#fff !important;
}
/* Tighter food cards and image slots */
.st-key-food_grid div[data-testid="stVerticalBlockBorderWrapper"] {
  padding:9px !important;
  border-width:2px !important;
}
.st-key-food_grid .food-photo-slot {
  width:112px;
  height:112px;
  margin:5px auto 10px;
  font-size:3rem;
}
.st-key-food_grid .food-title { font-size:1.05rem; margin:4px 0 !important; }
.st-key-food_grid .food-price { font-size:1rem; }
.st-key-food_grid div.stButton > button { min-height:2.2rem; padding:5px 8px; }
@media (max-width: 768px) {
  .st-key-food_grid [data-testid="stHorizontalBlock"] {
    display:grid !important;
    grid-template-columns:repeat(2,minmax(0,1fr)) !important;
    gap:9px !important;
  }
  .st-key-food_grid [data-testid="column"] { width:auto !important; min-width:0 !important; }
  .st-key-food_grid .food-photo-slot { width:92px; height:92px; font-size:2.5rem; }
  .st-key-food_grid .food-title { font-size:.95rem; }
  .st-key-food_grid div[data-testid="stVerticalBlockBorderWrapper"] { padding:7px !important; }
}

@media (max-width: 768px) {
  section[data-testid="stSidebar"] { display: none !important; }
  div[data-testid="stRadio"] {
    position: fixed !important;
    left: 0 !important;
    right: 0 !important;
    bottom: 0 !important;
    z-index: 999999 !important;
    background: #ffffff !important;
    padding: 9px 5px calc(9px + env(safe-area-inset-bottom)) 5px !important;
    border-top: 2px solid #d8b36a !important;
    box-shadow: 0 -3px 14px rgba(0,0,0,.12) !important;
  }
  div[data-testid="stRadio"] > label { display: none !important; }
  div[data-testid="stRadio"] div[role="radiogroup"] {
    display: flex !important;
    flex-wrap: nowrap !important;
    justify-content: space-around !important;
    gap: 2px !important;
  }
  div[data-testid="stRadio"] div[role="radiogroup"] label {
    flex: 1 1 20% !important;
    justify-content: center !important;
    padding: 5px 1px !important;
    font-size: 10px !important;
    text-align: center !important;
  }
  div[data-testid="stRadio"] div[role="radiogroup"] label p {
    font-size: 10px !important;
    white-space: normal !important;
    line-height: 1.15 !important;
  }
  .block-container { padding-bottom: 100px !important; }
}

/* Clean, spacious navigation tabs */
div[data-testid="stRadio"] {
  background: #ffffff !important;
  border: 1px solid #c9ddcf !important;
  border-radius: 16px !important;
  padding: 9px !important;
  box-shadow: 0 3px 12px rgba(22, 80, 48, .08) !important;
  margin: 8px 0 18px 0 !important;
}
div[data-testid="stRadio"] > label { display: none !important; }
div[data-testid="stRadio"] div[role="radiogroup"] {
  display: flex !important;
  flex-wrap: nowrap !important;
  justify-content: space-between !important;
  gap: 8px !important;
}
div[data-testid="stRadio"] div[role="radiogroup"] label {
  flex: 1 1 20% !important;
  justify-content: center !important;
  text-align: center !important;
  min-height: 46px !important;
  padding: 10px 8px !important;
  margin: 0 !important;
  border: 1px solid #d7e6db !important;
  border-radius: 11px !important;
  background: #f6faf7 !important;
  color: #245b3b !important;
  font-size: 14px !important;
  font-weight: 700 !important;
}
div[data-testid="stRadio"] div[role="radiogroup"] label p {
  font-size: 14px !important;
  line-height: 1.2 !important;
  white-space: normal !important;
  color: inherit !important;
  font-weight: 700 !important;
}
div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {
  background: #176b3a !important;
  border-color: #176b3a !important;
  color: #ffffff !important;
}
div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) p {
  color: #ffffff !important;
}
@media (max-width: 768px) {
  div[data-testid="stRadio"] {
    position: fixed !important;
    left: 0 !important;
    right: 0 !important;
    bottom: 0 !important;
    z-index: 999999 !important;
    border-radius: 15px 15px 0 0 !important;
    margin: 0 !important;
    padding: 8px 5px calc(8px + env(safe-area-inset-bottom)) 5px !important;
  }
  div[data-testid="stRadio"] div[role="radiogroup"] { gap: 5px !important; }
  div[data-testid="stRadio"] div[role="radiogroup"] label {
    min-height: 52px !important;
    padding: 9px 3px !important;
    font-size: 12px !important;
  }
  div[data-testid="stRadio"] div[role="radiogroup"] label p {
    font-size: 12px !important;
    line-height: 1.15 !important;
  }
  .block-container { padding-bottom: 105px !important; }
}

/* FOOD BUS compact menu rows and category chips */
.st-key-food_grid .food-photo-slot { width:76px !important; height:76px !important; margin:4px auto !important; font-size:2.1rem !important; }
.st-key-food_grid .food-title { font-size:1rem !important; font-weight:700; margin:0 0 3px !important; }
.st-key-food_grid .food-price { font-size:1rem !important; font-weight:700; margin:3px 0; }
.st-key-food_grid .food-availability { color:#18864b; font-size:11px; font-weight:650; }
.st-key-food_grid div.stButton > button { min-height:30px !important; width:auto !important; padding:3px 16px !important; font-size:12px !important; border-radius:7px !important; }
/* Compact category chips: wrap into close rows on phones, no stretched columns */
.st-key-category_filter { width:100% !important; margin:3px 0 10px !important; }
.st-key-category_filter [data-testid="stHorizontalBlock"] {
  display:flex !important; flex-wrap:nowrap !important; align-items:stretch !important;
  gap:7px !important; width:100% !important; margin:0 0 6px !important;
  overflow:visible !important;
}
.st-key-category_filter [data-testid="column"] {
  flex:1 1 0 !important; width:0 !important; min-width:0 !important;
  max-width:33.333% !important; padding:0 !important;
}
.st-key-category_filter div.stButton { width:100% !important; }
.st-key-category_filter div.stButton > button {
  display:flex !important; align-items:center !important; justify-content:center !important;
  box-sizing:border-box !important; width:100% !important; min-width:0 !important;
  min-height:34px !important; height:auto !important; padding:5px 4px !important;
  margin:0 !important; border-radius:16px !important; white-space:normal !important;
  overflow-wrap:anywhere !important; word-break:normal !important;
  font-size:11px !important; line-height:1.15 !important;
}
.st-key-category_filter div.stButton > button p {
  white-space:normal !important; overflow-wrap:anywhere !important; margin:0 !important;
}
@media (max-width:700px) {
  .st-key-category_filter [data-testid="stHorizontalBlock"] { gap:6px !important; }
  .st-key-category_filter [data-testid="column"] { max-width:33.333% !important; }
  .st-key-category_filter div.stButton > button { min-height:32px !important; font-size:10px !important; padding:4px 3px !important; }
}

/* FINAL OVERRIDE: category names stay on one line and scroll horizontally */
div[data-testid="stRadio"].st-key-menu_category_radio {
  width:100% !important;
  max-width:100% !important;
  min-width:0 !important;
  overflow:hidden !important;
  padding:4px 0 8px !important;
  margin:4px 0 14px !important;
  background:transparent !important;
  border:0 !important;
  box-shadow:none !important;
}
div[data-testid="stRadio"].st-key-menu_category_radio div[role="radiogroup"] {
  display:flex !important;
  flex-direction:row !important;
  flex-wrap:nowrap !important;
  justify-content:flex-start !important;
  align-items:center !important;
  gap:8px !important;
  width:100% !important;
  max-width:100% !important;
  overflow-x:auto !important;
  overflow-y:hidden !important;
  white-space:nowrap !important;
  scrollbar-width:thin !important;
}
div[data-testid="stRadio"].st-key-menu_category_radio div[role="radiogroup"] > label {
  display:flex !important;
  flex:0 0 auto !important;
  width:max-content !important;
  min-width:max-content !important;
  max-width:none !important;
  min-height:36px !important;
  white-space:nowrap !important;
  flex-wrap:nowrap !important;
  padding:7px 14px !important;
  margin:0 !important;
  border-radius:20px !important;
}
div[data-testid="stRadio"].st-key-menu_category_radio div[role="radiogroup"] > label p {
  display:inline-block !important;
  width:max-content !important;
  min-width:max-content !important;
  white-space:nowrap !important;
  overflow:visible !important;
  word-break:keep-all !important;
  overflow-wrap:normal !important;
  line-height:1.2 !important;
}

/* CATEGORY CHIPS: override global radio/navigation styles with full-width labels */
.st-key-menu_category_radio div[data-testid="stRadio"] {
  width:100% !important;
  max-width:100% !important;
  min-width:0 !important;
  overflow:hidden !important;
  background:transparent !important;
  border:0 !important;
  box-shadow:none !important;
  padding:4px 0 10px !important;
  margin:4px 0 14px !important;
}
.st-key-menu_category_radio div[data-testid="stRadio"] div[role="radiogroup"] {
  display:flex !important;
  flex-direction:row !important;
  flex-wrap:nowrap !important;
  justify-content:flex-start !important;
  align-items:center !important;
  gap:9px !important;
  width:100% !important;
  min-width:0 !important;
  overflow-x:auto !important;
  overflow-y:hidden !important;
  white-space:nowrap !important;
  padding:4px 2px 10px !important;
}
.st-key-menu_category_radio div[data-testid="stRadio"] div[role="radiogroup"] > label {
  display:inline-flex !important;
  flex:0 0 auto !important;
  flex-grow:0 !important;
  flex-shrink:0 !important;
  width:auto !important;
  min-width:max-content !important;
  max-width:none !important;
  white-space:nowrap !important;
  word-break:normal !important;
  overflow-wrap:normal !important;
  align-items:center !important;
  justify-content:center !important;
  padding:8px 15px !important;
  margin:0 !important;
}
.st-key-menu_category_radio div[data-testid="stRadio"] div[role="radiogroup"] > label p,
.st-key-menu_category_radio div[data-testid="stRadio"] div[role="radiogroup"] > label span {
  display:inline !important;
  flex:0 0 auto !important;
  width:auto !important;
  min-width:max-content !important;
  white-space:nowrap !important;
  word-break:keep-all !important;
  overflow-wrap:normal !important;
}

/* Force category chip BUTTON TEXT itself to remain horizontal */
.st-key-category_filter {
  width:100% !important;
  max-width:100% !important;
  overflow-x:auto !important;
  overflow-y:hidden !important;
  padding:4px 0 12px !important;
}
.st-key-category_filter [data-testid="stHorizontalBlock"] {
  display:flex !important;
  flex-direction:row !important;
  flex-wrap:nowrap !important;
  justify-content:flex-start !important;
  align-items:center !important;
  gap:8px !important;
  width:max-content !important;
  min-width:100% !important;
}
.st-key-category_filter [data-testid="column"] {
  flex:0 0 auto !important;
  width:max-content !important;
  min-width:max-content !important;
}
.st-key-category_filter [data-testid="stButton"] {
  width:max-content !important;
  min-width:max-content !important;
}
.st-key-category_filter [data-testid="stButton"] button {
  display:inline-flex !important;
  width:max-content !important;
  min-width:max-content !important;
  max-width:none !important;
  white-space:nowrap !important;
  word-break:normal !important;
  overflow-wrap:normal !important;
  writing-mode:horizontal-tb !important;
  padding:7px 15px !important;
  min-height:36px !important;
  border-radius:20px !important;
}
.st-key-category_filter [data-testid="stButton"] button p,
.st-key-category_filter [data-testid="stButton"] button span {
  display:inline !important;
  width:max-content !important;
  min-width:max-content !important;
  white-space:nowrap !important;
  word-break:keep-all !important;
  overflow-wrap:normal !important;
  writing-mode:horizontal-tb !important;
}

/* Hand-drawn Madhubani-inspired FOOD BUS banner */
.madhubani-hero { position:relative !important; display:flex !important; align-items:center !important; justify-content:center !important; min-height:250px !important; padding:16px 10px !important; overflow:hidden !important; background:radial-gradient(ellipse at center,#1d694b 0%,#123d31 72%,#713b2d 100%) !important; border-radius:18px !important; }
.folk-banner { position:absolute !important; inset:0 !important; width:100% !important; height:100% !important; pointer-events:none !important; }
.hero-copy { position:relative !important; z-index:2 !important; text-align:center !important; padding:13px 28px !important; border:1px solid rgba(246,215,123,.8) !important; border-radius:14px !important; background:rgba(18,72,43,.88) !important; box-shadow:0 4px 18px rgba(0,0,0,.22) !important; }
.hero-copy h1 { color:#fff4d2 !important; font-size:clamp(1.8rem,4vw,3rem) !important; line-height:1.1 !important; margin:0 0 6px !important; letter-spacing:1.5px !important; }
.hero-copy p { color:#f6dca0 !important; margin:0 !important; font-size:clamp(.78rem,1.5vw,1rem) !important; }
@media (max-width:700px) { .madhubani-hero { min-height:170px !important; } .folk-banner { opacity:.72 !important; } .hero-copy { padding:10px 15px !important; } }

/* GLOBAL ROYAL INDIAN HERITAGE THEME — shared by every app page */
.stApp {
  background:
    radial-gradient(ellipse at 8% 12%, rgba(191,139,57,.13), transparent 28%),
    radial-gradient(ellipse at 92% 18%, rgba(128,47,43,.10), transparent 27%),
    radial-gradient(ellipse at 50% 100%, rgba(23,96,68,.09), transparent 38%),
    repeating-linear-gradient(135deg, rgba(183,139,65,.025) 0 2px, transparent 2px 18px),
    linear-gradient(145deg,#fff8e9 0%,#f5e8d2 48%,#efe0c6 100%) !important;
  background-attachment:fixed !important;
}
[data-testid="stAppViewContainer"] {
  background:
    radial-gradient(circle at 0 0, rgba(202,160,83,.10), transparent 24%),
    radial-gradient(circle at 100% 100%, rgba(117,53,43,.08), transparent 26%) !important;
}
.block-container { position:relative; }
h1,h2,h3,h4 { color:#713b2d !important; }
p, label, [data-testid="stMarkdownContainer"] { color:#49372d; }
[data-testid="stHeader"] { background:rgba(255,248,233,.88) !important; }
[data-testid="stToolbar"] { background:transparent !important; }
div[data-testid="stVerticalBlockBorderWrapper"] {
  background:linear-gradient(145deg,rgba(255,253,247,.97),rgba(249,239,219,.96)) !important;
  border:1px solid #c89b52 !important;
  border-radius:18px !important;
  box-shadow:0 7px 22px rgba(91,51,29,.10), inset 0 0 0 3px rgba(226,195,132,.16) !important;
}
div[data-testid="stRadio"] {
  background:linear-gradient(110deg,#fff8e8,#f2e3c8) !important;
  border:1px solid #c89b52 !important;
  box-shadow:0 5px 16px rgba(91,51,29,.12) !important;
}
div[data-testid="stRadio"] div[role="radiogroup"] label {
  background:linear-gradient(180deg,#fffdf7,#f4e8d4) !important;
  border:1px solid #d0ad70 !important;
  color:#713b2d !important;
}
div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {
  background:linear-gradient(135deg,#176044,#0e4935) !important;
  border-color:#d5ad62 !important;
  color:#fff7e5 !important;
}
div.stButton > button {
  background:linear-gradient(135deg,#176044,#0f4935) !important;
  color:#fff8e9 !important;
  border:1px solid #c99a42 !important;
  box-shadow:0 3px 9px rgba(83,53,25,.12) !important;
}
div.stButton > button:hover {
  background:linear-gradient(135deg,#8d382f,#672b29) !important;
  border-color:#e2bd73 !important;
}
input, textarea, [data-baseweb="select"] > div {
  background:#fffdf7 !important;
  border-color:#cba96d !important;
  border-radius:11px !important;
}
[data-testid="stAlert"] {
  background:linear-gradient(120deg,#fff8e9,#f3e6cf) !important;
  border:1px solid #d0ad70 !important;
  border-radius:13px !important;
}
hr { border-color:rgba(174,126,54,.45) !important; }
[data-testid="stCaptionContainer"] { color:#79604a !important; }
.hero, .madhubani-hero {
  border:3px double #edcf83 !important;
  box-shadow:0 9px 26px rgba(65,39,24,.22), inset 0 0 0 5px rgba(255,231,174,.12) !important;
}
.ad-strip {
  background:linear-gradient(90deg,#fff1cf,#f5dfb4,#fff1cf) !important;
  border-color:#b98437 !important;
  box-shadow:0 4px 13px rgba(91,51,29,.09) !important;
}
[data-testid="stSidebar"] {
  background:linear-gradient(180deg,#f5e5c9,#ead5b4) !important;
  border-right:2px solid #c89b52 !important;
}
[data-testid="stSidebar"] * { color:#65392c !important; }
@media (max-width:768px) {
  .stApp {
    background:
      radial-gradient(circle at 0 0, rgba(191,139,57,.12), transparent 30%),
      linear-gradient(145deg,#fff8e9,#f1e2ca) !important;
  }
  div[data-testid="stVerticalBlockBorderWrapper"] { border-radius:14px !important; }
}


/* Subtle Madhubani-inspired finish: restrained borders and warm Indian colors */
.stApp { background:linear-gradient(145deg,#fffaf0 0%,#f8f0df 100%); }
section[data-testid="stSidebar"] { background:#f5ecd9; border-right:2px solid #d8c49b; }
section[data-testid="stSidebar"] * { color:#554036; }
div[data-testid="stVerticalBlockBorderWrapper"], div[data-testid="stExpander"], div[data-testid="stForm"], div[data-testid="stPopover"], div[data-testid="stAlert"], div[data-testid="stMetric"] { border:1px solid #d8c49b !important; border-radius:12px !important; background:#fffdf8 !important; box-shadow:0 2px 8px rgba(86,43,28,.05) !important; }
div[data-testid="stTabs"] button[role="tab"] { color:#69483a !important; border-radius:8px 8px 0 0 !important; }
div[data-testid="stTabs"] button[aria-selected="true"] { color:#18563d !important; border-bottom:2px solid #b88b42 !important; }
div[data-testid="stRadio"] label, div[data-testid="stCheckbox"] label { color:#554036 !important; }
div[data-testid="stTextInput"] input, div[data-testid="stTextArea"] textarea, div[data-testid="stNumberInput"] input, div[data-testid="stSelectbox"] div[role="combobox"] { border:1px solid #d8c49b !important; border-radius:8px !important; background:#fffdf8 !important; color:#3c3028 !important; }
div.stButton > button, div.stDownloadButton > button, button[kind="primary"] { background:#18563d !important; color:#fffaf0 !important; border:1px solid #c5a66b !important; border-radius:9px !important; box-shadow:none !important; }
div.stButton > button:hover { background:#24694b !important; }
div[data-testid="stDataFrame"], div[data-testid="stTable"] { border:1px solid #d8c49b; border-radius:10px; overflow:hidden; }
hr { border-color:#dfd0ad !important; }


/* Small Madhubani accents beyond the hero: quiet corner flourishes on content panels */
div[data-testid="stVerticalBlockBorderWrapper"] { position:relative; }
div[data-testid="stVerticalBlockBorderWrapper"]::after {
  content:"❀";
  position:absolute; right:10px; bottom:5px;
  color:#b88b42; font-size:13px; opacity:.55;
  pointer-events:none;
}
.st-key-category_filter [data-testid="stButton"] button,
.st-key-menu_category_radio [role="radio"] {
  border:1px solid #d8c49b !important;
}
.st-key-category_filter [data-testid="stButton"] button[ kind="primary"],
.st-key-category_filter [data-testid="stButton"] button:focus-visible {
  outline:1px solid #b88b42 !important;
}
.food-title::after { content:"  ❀"; color:#b88b42; font-size:.72em; }
.food-price { color:#18563d !important; }
.ad-strip { border:1px solid #d8c49b !important; background:#fff8e9 !important; }

/* FOOD MENU CATEGORY BARS: stronger contrast and clearer typography */
.st-key-category_filter div[data-testid="stButton"] > button,
.st-key-category_filter div[data-testid="stButton"] > button p,
.st-key-category_filter div[data-testid="stButton"] > button span {
  color:#fff8e9 !important;
  font-family:'Trebuchet MS', Arial, sans-serif !important;
  font-weight:800 !important;
  letter-spacing:.15px !important;
  text-shadow:0 1px 1px rgba(0,0,0,.22) !important;
}
.st-key-category_filter div[data-testid="stButton"] > button {
  background:linear-gradient(135deg,#176044 0%,#0e4935 100%) !important;
  border:1px solid #c99a42 !important;
}
.st-key-category_filter div[data-testid="stButton"] > button:hover {
  color:#fff8e9 !important;
  background:linear-gradient(135deg,#8d382f 0%,#672b29 100%) !important;
}

</style>
""", unsafe_allow_html=True)

# ---------- SESSION DATA ----------
for key, default in {
    "cart": {}, "orders": [], "memberships": [], "category": "All"
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

# Demo menu prices in rupees. These are editable sample prices.
menu = [
    {"name":"Margherita Pizza","category":"Pizza","price":99,"description":"Classic tomato and cheese pizza","emoji":"🍕"},
    {"name":"Veg Loaded Pizza","category":"Pizza","price":119,"description":"Pizza topped with mixed vegetables","emoji":"🍕"},
    {"name":"Cheese Corn Pizza","category":"Pizza","price":119,"description":"Pizza with cheese and sweet corn","emoji":"🍕"},
    {"name":"Classic Veg Burger","category":"Burger","price":59,"description":"Vegetable patty burger","emoji":"🍔"},
    {"name":"Veg Cheese Burger","category":"Burger","price":79,"description":"Vegetable burger with cheese","emoji":"🍔"},
    {"name":"Chicken Burger","category":"Burger","price":99,"description":"Chicken patty burger","emoji":"🍔"},
    {"name":"Veg Grilled Sandwich","category":"Sandwiches","price":59,"description":"Grilled vegetable sandwich","emoji":"🥪"},
    {"name":"Veg Cheese Sandwich","category":"Sandwiches","price":79,"description":"Grilled sandwich with cheese","emoji":"🥪"},
    {"name":"Egg Cheese Sandwich","category":"Sandwiches","price":89,"description":"Egg and cheese grilled sandwich","emoji":"🥪"},
    {"name":"French Fries","category":"Snacks","price":59,"description":"Crispy salted potato fries","emoji":"🍟"},
    {"name":"Vada Pav","category":"Snacks","price":25,"description":"Mumbai-style potato vada pav","emoji":"🥪"},
    {"name":"Veg Momos","category":"Momos & Chinese","price":69,"description":"Steamed vegetable momos","emoji":"🥟"},
    {"name":"Chicken Momos","category":"Momos & Chinese","price":99,"description":"Steamed chicken momos","emoji":"🥟"},
    {"name":"Veg Hakka Noodles","category":"Momos & Chinese","price":89,"description":"Indo-Chinese vegetable noodles","emoji":"🍜"},
    {"name":"Egg Hakka Noodles","category":"Momos & Chinese","price":99,"description":"Hakka noodles with egg","emoji":"🍜"},
    {"name":"Veg Fried Rice","category":"Momos & Chinese","price":89,"description":"Indo-Chinese vegetable fried rice","emoji":"🍚"},
    {"name":"Egg Fried Rice","category":"Momos & Chinese","price":99,"description":"Fried rice with egg","emoji":"🍚"},
    {"name":"Veg Manchurian","category":"Momos & Chinese","price":99,"description":"Vegetable Manchurian starter","emoji":"🥡"},
    {"name":"Egg Roll","category":"Rolls","price":79,"description":"Indian-style egg roll","emoji":"🌯"},
    {"name":"Chicken Roll","category":"Rolls","price":99,"description":"Indian-style chicken roll","emoji":"🌯"},
    {"name":"Chicken Biryani","category":"Quick Meals","price":129,"description":"Chicken biryani meal","emoji":"🍗"},
    {"name":"Cold Coffee","category":"Drinks","price":60,"description":"Chilled coffee","emoji":"🥤"},
    {"name":"Fresh Lime Soda","category":"Drinks","price":35,"description":"Fresh lime soda","emoji":"🍋"},
]

plans = {
    "Daily Thali (1 Day)": 120,
    "2-Day Thali Plan": 240,
    "Weekly Membership": 500,
    "Monthly Membership": 1800
}

# ---------- BRAND HEADER ----------
st.markdown("""
<div class="hero madhubani-hero">
<svg class="folk-banner" viewBox="0 0 1200 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Indian Madhubani-inspired folk art featuring Taj Mahal, elephants, peacocks and floral motifs">
<defs>
 <pattern id="dotsA" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.7" fill="#f6d77b"/><circle cx="9" cy="9" r="1.4" fill="#e97854"/></pattern>
 <pattern id="stripesA" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M0 0L10 10M-3 3L3 -3M7 13L13 7" stroke="#f4d27a" stroke-width="1.4"/></pattern>
</defs>
<rect x="7" y="7" width="1186" height="236" rx="17" fill="none" stroke="#f6d77b" stroke-width="5"/>
<rect x="17" y="17" width="1166" height="216" rx="12" fill="none" stroke="#f6d77b" stroke-width="1.8" stroke-dasharray="3 6"/>
<!-- ornamental floral corners -->
<g stroke="#f6d77b" stroke-width="3" stroke-linejoin="round" fill="#d85b49">
 <path d="M38 50Q65 24 91 50Q65 76 38 50ZM91 50Q117 24 143 50Q117 76 91 50ZM65 76Q65 42 91 27Q117 42 117 76" />
 <path d="M1109 50Q1135 24 1161 50Q1135 76 1109 50ZM1057 50Q1083 24 1109 50Q1083 76 1057 50ZM1083 76Q1083 42 1109 27Q1135 42 1135 76"/>
 <path d="M38 200Q65 174 91 200Q65 226 38 200ZM91 200Q117 174 143 200Q117 226 91 200Z M1057 200Q1083 174 1109 200Q1083 226 1057 200ZM1109 200Q1135 174 1161 200Q1135 226 1109 200Z"/>
</g>
<!-- lotus flowers and Rajasthani-inspired ornamental vines -->
<g stroke="#f6d77b" stroke-width="3" stroke-linejoin="round">
 <g transform="translate(235 0)">
  <path d="M0 184Q-37 150 -20 126Q-4 136 0 158Q4 136 20 126Q37 150 0 184Z" fill="#d85b49"/>
  <path d="M0 184Q-27 163 -12 143Q0 151 0 168Q12 151 24 143Q39 163 0 184Z" fill="#f1b84b"/>
  <path d="M-35 184Q-48 164 -32 153Q-18 165 -18 184M35 184Q48 164 32 153Q18 165 18 184" fill="#2d9b72"/>
  <path d="M-47 187Q0 199 47 187M0 184V207" fill="none"/>
  <circle cx="0" cy="163" r="5" fill="#f8e6b8"/>
 </g>
 <g transform="translate(965 0)">
  <path d="M0 184Q-37 150 -20 126Q-4 136 0 158Q4 136 20 126Q37 150 0 184Z" fill="#d85b49"/>
  <path d="M0 184Q-27 163 -12 143Q0 151 0 168Q12 151 24 143Q39 163 0 184Z" fill="#f1b84b"/>
  <path d="M-35 184Q-48 164 -32 153Q-18 165 -18 184M35 184Q48 164 32 153Q18 165 18 184" fill="#2d9b72"/>
  <path d="M-47 187Q0 199 47 187M0 184V207" fill="none"/>
  <circle cx="0" cy="163" r="5" fill="#f8e6b8"/>
 </g>
</g>
<!-- Taj Mahal -->
<g transform="translate(0 1)" stroke="#f6d77b" stroke-width="3" stroke-linejoin="round">
 <path d="M478 183V125L510 99L542 125V183ZM658 183V125L690 99L722 125V183Z" fill="#e9dfc5"/>
 <path d="M514 183V105Q600 18 686 105V183Z" fill="#f4e8ca"/>
 <path d="M570 183V132Q600 91 630 132V183Z" fill="#c85a48"/>
 <path d="M540 183V139Q555 117 570 139V183M630 183V139Q645 117 660 139V183" fill="#d36a50"/>
 <path d="M600 38V20M591 27H609M600 20L594 12L600 4L606 12Z" fill="#e6a64d"/>
 <path d="M510 99V80M500 87H520M690 99V80M680 87H700M478 125V108M468 115H488M722 125V108M712 115H732" fill="none"/>
 <path d="M475 183H725M490 193H710" fill="none"/>
 <path d="M586 183V153Q600 132 614 153V183" fill="#f6d77b"/>
 <path d="M555 105Q600 65 645 105M575 112Q600 91 625 112" fill="none"/>
</g>
<!-- floral vines and dots -->
<g fill="none" stroke="#f6d77b" stroke-width="2.4">
 <path d="M170 44Q220 15 270 44T370 44M830 44Q880 15 930 44T1030 44"/>
 <path d="M170 215Q220 185 270 215T370 215M830 215Q880 185 930 215T1030 215"/>
 <path d="M185 44q-12 -18 -24 0q12 18 24 0M245 44q-12 -18 -24 0q12 18 24 0M305 44q-12 -18 -24 0q12 18 24 0M865 44q-12 -18 -24 0q12 18 24 0M925 44q-12 -18 -24 0q12 18 24 0M985 44q-12 -18 -24 0q12 18 24 0"/>
 <path d="M185 215q-12 -18 -24 0q12 18 24 0M245 215q-12 -18 -24 0q12 18 24 0M305 215q-12 -18 -24 0q12 18 24 0M865 215q-12 -18 -24 0q12 18 24 0M925 215q-12 -18 -24 0q12 18 24 0M985 215q-12 -18 -24 0q12 18 24 0"/>
</g>
<g fill="#f6d77b"><circle cx="405" cy="54" r="4"/><circle cx="430" cy="74" r="3"/><circle cx="795" cy="54" r="4"/><circle cx="770" cy="74" r="3"/><circle cx="405" cy="195" r="4"/><circle cx="795" cy="195" r="4"/></g>
</svg>
<div class="hero-copy"><h1>🚌 FOOD BUS</h1><p>Good Food. Great Value. Easy Ordering.</p></div>
</div>
""", unsafe_allow_html=True)

st.sidebar.title("🚌 FOOD BUS")

def navigate_to(target):
    st.session_state.main_navigation = target

page = st.radio(
    "Navigation",
    ["Home", "Food Menu", "My Cart", "Mess Membership", "My Orders"],
    horizontal=True,
    label_visibility="collapsed",
    key="main_navigation"
)
# Navigation labels are plain text for a cleaner, professional look

if page == "Home":
    st.title("Welcome to FOOD BUS!")
    st.caption("Good Food. Great Value. Easy Ordering.")

    # Reserved, intentionally blank advertisement slot.
    # Future advertisements can be managed from a database-backed admin setting.
    with st.container(border=True):
        st.markdown(
            '<div style="min-height:82px;display:flex;align-items:center;justify-content:center;color:#9a8668;font-size:13px;">Advertisement space</div>',
            unsafe_allow_html=True,
        )

    menu_col, membership_col = st.columns(2, gap="small")
    with menu_col:
        with st.container(border=True):
            st.markdown("**🍔 FOOD MENU**")
            st.caption("Pizza • Burgers • Sandwiches • Momos • More")
            st.button(
                "Explore Menu",
                key="home_menu",
                use_container_width=True,
                on_click=navigate_to,
                args=("Food Menu",),
            )
    with membership_col:
        with st.container(border=True):
            st.markdown("**🍱 MESS MEMBERSHIP**")
            st.caption("Daily ₹120 • Weekly ₹500 • Monthly ₹1,800")
            st.button(
                "View Plans",
                key="home_membership",
                use_container_width=True,
                on_click=navigate_to,
                args=("Mess Membership",),
            )

    st.caption("Choose a section above to get started.")

elif page == "Food Menu":
    st.title("Explore Our Food Menu")
    search_terms = [item["name"] for item in menu]
    scroll_count = len(search_terms)
    visible_terms = "".join(f"<span>{term}</span>" for term in search_terms)
    st.markdown(f"""<style>
    .search-rotate {{ display:block; height:1.55em; overflow:hidden; color:#e83e8c; font-weight:800; }}
    .search-rotate-inner {{ display:block; animation:foodscroll {scroll_count * 2}s steps({scroll_count}) infinite; }}
    .search-rotate-inner span {{ display:block; height:1.55em; line-height:1.55em; }}
    @keyframes foodscroll {{ to {{ transform:translateY(-{scroll_count * 1.55}em); }} }}
    </style>""", unsafe_allow_html=True)
    st.markdown(f"""<div class="search-hint">Search suggestions — try:</div><div class="search-rotate"><div class="search-rotate-inner">{visible_terms}<span>{search_terms[0]}</span></div></div>""", unsafe_allow_html=True)
    search = st.text_input("Search food", placeholder="Search by food name...", label_visibility="collapsed")
    categories = ["All", "Pizza", "Burger", "Sandwiches", "Snacks", "Momos & Chinese", "Rolls", "Quick Meals", "Drinks"]
    st.write("**Categories**")
    with st.container(key="category_filter"):
        # Three compact chips per row keeps long labels separated on narrow phone screens.
        for row_start in range(0, len(categories), 3):
            category_cols = st.columns(3, gap="small")
            for col_index, category in enumerate(categories[row_start:row_start + 3]):
                category_index = row_start + col_index
                with category_cols[col_index]:
                    if st.button(category, key="category_chip_" + str(category_index), use_container_width=True):
                        st.session_state.category = category
    selected_category = st.session_state.category
    if selected_category != "All":
        st.caption("Showing: " + selected_category)
    query = search.strip().lower()
    filtered_menu = [
        item for item in menu
        if (selected_category == "All" or item["category"] == selected_category)
        and (not query or query in item["name"].lower() or query in item["category"].lower())
    ]
    if not filtered_menu:
        st.warning("No food items found. Try another search.")
    with st.container(key="food_grid"):
        for index, item in enumerate(filtered_menu):
            with st.container(border=True):
                image_path = {
                    "Puran Poli": "assets/food/puran_poli.jpg",
                    "Mayo Pizza": "assets/food/mayo_pizza.jpg",
                    "Veg Pizza": "Veg_Pizza.jpg",
                    "Cheese Pizza": "Cheese_Pizza.jpg",
                    "Corn Pizza": "Corn_Pizza.jpg",
                    "Paneer Pizza": "Paneer_Pizza.jpg",
                    "Margherita Pizza": "Margherita_Pizza.jpg",
                    "Farmhouse Pizza": "Farmhouse_Pizza.jpg",
                    "Peri Peri Pizza": "Peri_Peri_Pizza.jpg",
                    "Cheese Burst Pizza": "Cheese_Burst_Pizza.jpg",
                    "Pizza Combo": "file_000000001d448211b10cefebb393c4e4.png",
                    "Veg Burger": "Veg_Burger.jpg",
                    "Palak Paneer": "assets/IMG_20261119_154246.jpg",
                }.get(item["name"])

                if image_path:
                    details_col, image_col = st.columns([4, 1], vertical_alignment="center")
                else:
                    details_col = st.container()
                    image_col = None

                with details_col:
                    st.markdown(f"<div class='food-title'>{item['name']}</div>", unsafe_allow_html=True)
                    st.caption(item["description"])
                    st.markdown(f"<div class='food-price'>₹{item['price']}</div>", unsafe_allow_html=True)
                    if st.button("ADD", key="add_" + str(index) + "_" + item["name"]):
                        name = item["name"]
                        st.session_state.cart[name] = st.session_state.cart.get(name, 0) + 1
                        st.success("Added to cart!")
                        st.rerun()

                if image_path and image_col:
                    image_urls = {
                        "assets/food/puran_poli.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/assets/food/puran_poli.jpg",
                        "assets/food/mayo_pizza.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/assets/food/mayo_pizza.jpg",
                        "Veg_Pizza.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/Veg_Pizza.jpg",
                        "Cheese_Pizza.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/Cheese_Pizza.jpg",
                        "Corn_Pizza.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/Corn_Pizza.jpg",
                        "Paneer_Pizza.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/Paneer_Pizza.jpg",
                        "Margherita_Pizza.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/Margherita_Pizza.jpg",
                        "Farmhouse_Pizza.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/Farmhouse_Pizza.jpg",
                        "Peri_Peri_Pizza.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/Peri_Peri_Pizza.jpg",
                        "Cheese_Burst_Pizza.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/Cheese_Burst_Pizza.jpg",
                        "file_000000001d448211b10cefebb393c4e4.png": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/file_000000001d448211b10cefebb393c4e4.png",
                        "Veg_Burger.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/Veg_Burger.jpg",
                        "assets/IMG_20261119_154246.jpg": "https://raw.githubusercontent.com/sanketkaliwale-cpu/food-bus/main/assets/IMG_20261119_154246.jpg",
                    }
                    with image_col:
                        st.markdown(
                            f'<img src="{image_urls[image_path]}" width="120" style="max-width:100%;height:auto;object-fit:contain;border-radius:8px;">',
                            unsafe_allow_html=True
                        )
    
elif page == "My Cart":
    st.title("My Cart")
    cart = st.session_state.cart
    if not cart:
        st.info("Your cart is empty.")
    else:
        total = 0
        for name, quantity in list(cart.items()):
            item = next((x for x in menu if x["name"] == name), None)
            if item is None:
                continue
            subtotal = item["price"] * quantity
            total += subtotal
            with st.container(border=True):
                details_col, quantity_col, remove_col = st.columns([3, 2, 1])
                with details_col:
                    st.write("**" + name + "**")
                    st.caption(f"₹{item['price']} each")
                    st.write(f"Subtotal: ₹{subtotal}")
                with quantity_col:
                    st.caption("QUANTITY")
                    minus_col, count_col, plus_col = st.columns([1, 1, 1], gap="small")
                    with minus_col:
                        if st.button("−", key="minus_" + name, use_container_width=True):
                            if quantity <= 1:
                                del st.session_state.cart[name]
                            else:
                                st.session_state.cart[name] = quantity - 1
                            st.rerun()
                    with count_col:
                        st.markdown(
                            f"<div style='text-align:center;padding-top:7px;font-weight:800;'>{quantity}</div>",
                            unsafe_allow_html=True,
                        )
                    with plus_col:
                        if st.button("+", key="plus_" + name, use_container_width=True):
                            st.session_state.cart[name] = quantity + 1
                            st.rerun()
                with remove_col:
                    st.caption(" ")
                    if st.button("Remove", key="remove_" + name, use_container_width=True):
                        del st.session_state.cart[name]
                        st.rerun()
        st.divider()
        st.subheader("Total Amount: ₹" + str(total))
        st.subheader("Delivery Details")
        customer_name = st.text_input("Customer Name")
        phone = st.text_input("Phone Number")
        address = st.text_area("Delivery Address")
        if st.button("Place Demo Order"):
            if not customer_name or not phone or not address:
                st.warning("Please fill all delivery details.")
            elif not phone.isdigit() or len(phone) != 10:
                st.warning("Please enter a valid 10-digit phone number.")
            else:
                order = {
                    "type": "Food Order", "customer": customer_name,
                    "items": dict(st.session_state.cart), "total": total,
                    "date": datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%d-%m-%Y %I:%M %p")
                }
                st.session_state.orders.append(order)
                st.session_state.cart = {}
                st.success("Demo order placed successfully!")
                st.info("No real payment or delivery has been processed.")
                st.rerun()

elif page == "Mess Membership":
    st.title("Mess Membership Plans")
    st.write("Choose a membership according to your stay and needs.")
    for plan_name, price in plans.items():
        with st.container(border=True):
            c1, c2 = st.columns([3, 1])
            with c1:
                st.subheader(plan_name)
                st.write("Affordable food membership plan")
            with c2:
                st.subheader("₹" + str(price))
    st.divider()
    st.subheader("Select Your Membership")
    selected_plan = st.selectbox("Choose Plan", list(plans.keys()))
    member_name = st.text_input("Member Name")
    member_phone = st.text_input("Member Phone Number")
    if st.button("Choose Membership"):
        if not member_name or not member_phone:
            st.warning("Please enter your name and phone number.")
        elif not member_phone.isdigit() or len(member_phone) != 10:
            st.warning("Please enter a valid 10-digit phone number.")
        else:
            membership = {
                "type": "Mess Membership", "customer": member_name,
                "plan": selected_plan, "price": plans[selected_plan],
                "date": datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%d-%m-%Y %I:%M %p")
            }
            st.session_state.memberships.append(membership)
            st.session_state.orders.append(membership)
            st.success("Demo membership selected successfully!")
            st.info("This is a demo selection, not a paid subscription.")

elif page == "My Orders":
    st.title("My Orders")
    if not st.session_state.orders:
        st.info("No orders yet.")
    else:
        for index, order in enumerate(reversed(st.session_state.orders), start=1):
            with st.container(border=True):
                st.subheader("Order / Membership #" + str(index))
                st.write("Type:", order["type"])
                st.write("Customer:", order["customer"])
                st.write("Date:", order["date"])
                if order["type"] == "Food Order":
                    st.markdown("**Ordered Items**")
                    items = order.get("items", {})
                    if isinstance(items, dict) and items:
                        for item_name, quantity in items.items():
                            item_label = "item" if quantity == 1 else "items"
                            st.write(f"{item_name} — Quantity: {quantity} {item_label}")
                    else:
                        st.write("No item details available.")
                    st.markdown(f"**Total Amount: ₹{order['total']}**")
                else:
                    st.write("Membership Plan:", order["plan"])
                    st.write("Membership Price: ₹", order["price"])

st.divider()
st.caption("FOOD BUS | Food Ordering & Mess Membership")
st.caption("Demo Version 4 • Sample prices only; local menu listings researched, but supplier availability and prices must be confirmed before launch.")

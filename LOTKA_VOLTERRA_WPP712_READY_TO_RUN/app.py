from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parent
ASSET = ROOT / "assets"
DATA = ROOT / "data" / "processed" / "produksi_tahunan_wpp712_2019_2025.csv"
RAW_T = ROOT / "data" / "raw" / "data_teri_raw2019-2025.csv"
RAW_K = ROOT / "data" / "raw" / "data_tongkol_raw2019-2025.csv"

st.set_page_config(page_title="Marine Ecology | WPPNRI 712", page_icon="🐟", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;600;700;800&display=swap');

/* =========================================
   HEADER WEBSITE MARINE ECOLOGY EXPLORER
========================================= */

.site-header {
    position: relative;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    padding: 22px 26px;
    margin: 12px 0 24px 0;
    border: 1px solid rgba(142, 211, 206, .25);
    border-radius: 18px;

    background:
        radial-gradient(
            circle at 88% 10%,
            rgba(54,181,194,.28),
            transparent 28%
        ),
        linear-gradient(
            115deg,
            #061F2B 0%,
            #0A5965 58%,
            #117B82 100%
        );

    box-shadow: 0 10px 28px rgba(6,31,43,.13);
    overflow: hidden;
}

.site-header:after {
    content: "〰";
    position: absolute;
    right: 22px;
    bottom: -43px;
    font-size: 125px;
    line-height: 1;
    color: rgba(255,255,255,.08);
    pointer-events: none;
}

.site-brand {
    display: flex;
    align-items: center;
    gap: 14px;
    position: relative;
    z-index: 1;
}

.site-brand-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 48px;
    height: 48px;
    flex: 0 0 48px;
    border-radius: 14px;
    background: rgba(255,255,255,.13);
    border: 1px solid rgba(255,255,255,.22);
    font-size: 25px;
}

.site-brand-title {
    color: #FFFFFF !important;
    font-family: 'Manrope', sans-serif;
    font-size: 1.12rem;
    font-weight: 800;
    letter-spacing: -.025em;
    line-height: 1.25;
}

.site-brand-subtitle {
    color: #C6E5E5 !important;
    font-size: .78rem;
    margin-top: 4px;
    letter-spacing: .035em;
}

.site-header-tag {
    position: relative;
    z-index: 1;
    color: #D5F3EF !important;
    background: rgba(255,255,255,.10);
    border: 1px solid rgba(255,255,255,.22);
    border-radius: 999px;
    padding: 8px 13px;
    font-size: .75rem;
    font-weight: 700;
    white-space: nowrap;
}

/* =========================================
   JARAK DAN POSISI MENU NAVIGASI
========================================= */

/* Tampilan layar kecil */
@media (max-width: 700px) {
    .site-header {
        align-items: flex-start;
        padding: 16px;
        margin-bottom: 17px;
    }

    .site-header-tag {
        display: none;
    }

    .site-brand-title {
        font-size: .98rem;
    }

    .site-brand-subtitle {
        font-size: .7rem;
    }
}
.stApp{background:#F3F7F7;color:#173746;font-family:'DM Sans',sans-serif}
.block-container{max-width:1220px;padding-top:1.1rem;padding-bottom:3rem}
h1,h2,h3,h4{font-family:'Manrope',sans-serif!important;color:#092C3E!important;letter-spacing:-.025em}
p,li,label{color:#294957}
[data-testid="stMetric"]{background:white;border:1px solid #DCE8E8;border-radius:16px;padding:16px;box-shadow:0 5px 18px #092c3e0a}
[data-testid="stMetricLabel"]{color:#637B86!important}
[data-testid="stMetricValue"]{color:#092C3E!important}
/* Navigasi utama dibuat sticky */
div[data-testid="stRadio"]{
    position:sticky;
    top:3.15rem;
    z-index:999;
    background:rgba(243,247,247,.96);
    backdrop-filter:blur(12px);
    -webkit-backdrop-filter:blur(12px);
    padding:9px 0;
    margin:12px 0 1.5rem 0;
    border-bottom:1px solid #DCE8E8;
    box-shadow:0 7px 16px #092c3e0a;
}
div[data-testid="stRadio"]>label{display:none}
div[role="radiogroup"]{gap:7px;background:#E7EFF0;border:1px solid #D8E5E6;border-radius:14px;padding:7px}
div[role="radiogroup"] label{border-radius:10px;padding:7px 12px}
div[role="radiogroup"] label[data-checked="true"]{background:#092C3E;color:white!important}
div[role="radiogroup"] label[data-checked="true"] p{color:white!important}
.stButton>button,.stDownloadButton>button{border-radius:10px;background:#0C6871;color:white;border:0;font-weight:700}
.hero{background:linear-gradient(110deg,#061F2B 0%,#0A5965 100%);padding:42px;border-radius:23px;margin:10px 0 24px;position:relative;overflow:hidden}
.hero:after{content:'〰';position:absolute;right:20px;bottom:-80px;font-size:240px;color:#ffffff0c}
.eyebrow,.kicker{color:#168C8C!important;text-transform:uppercase;letter-spacing:.15em;font-size:.74rem;font-weight:800}
.hero .eyebrow{color:#8ED3CE!important}
.hero h1{color:white!important;font-size:clamp(2rem,4vw,3.2rem);line-height:1.1;max-width:850px;margin:.6rem 0}
.hero p{color:#D6E8E9!important;max-width:780px;font-size:1.04rem;line-height:1.7}
.pill{display:inline-block;border:1px solid #8ed3ce55;background:#8ed3ce18;color:#BDECE7;border-radius:99px;padding:6px 12px;margin:5px 5px 0 0;font-size:.78rem}
.lead{font-size:1.04rem;line-height:1.75;color:#58717B;max-width:900px}
.card{background:white;border:1px solid #DCE8E8;border-radius:16px;padding:18px 20px;margin:9px 0;box-shadow:0 5px 18px #092c3e08}
.card p{color:#58717B;line-height:1.65;margin:4px 0 0}
.fact{background:#E4F1EF;border-left:4px solid #168C8C;border-radius:0 13px 13px 0;padding:17px 19px;margin:14px 0;color:#315762}
.fact strong{color:#0C5962}
.small{color:#718690;font-size:.82rem;line-height:1.6}
.ref{background:white;border:1px solid #DCE8E8;border-radius:12px;padding:14px 17px;margin:9px 0}
.ref p{font-size:.91rem;line-height:1.55;margin:0;color:#405D68}
.ref a{color:#0C7580;font-weight:700;text-decoration:none}
hr{border-color:#DCE8E8}

/* ===== INTERACTIVE ELEMENTS: OCEAN BLUE / TEAL ===== */

/* Primary action buttons */
.stButton > button,
.stDownloadButton > button,
[data-testid="stFormSubmitButton"] button,
[data-testid="stLinkButton"] a {
    background: linear-gradient(135deg, #0B6477 0%, #1496A5 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid #0B6477 !important;
    border-radius: 11px !important;
    min-height: 42px;
    padding: 0.55rem 1.15rem !important;
    font-weight: 700 !important;
    box-shadow: 0 3px 10px rgba(11, 100, 119, 0.16) !important;
    transition: background .22s ease, transform .22s ease,
                box-shadow .22s ease, border-color .22s ease !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover,
[data-testid="stLinkButton"] a:hover {
    background: linear-gradient(135deg, #084C5B 0%, #0B6477 100%) !important;
    color: #FFFFFF !important;
    border-color: #084C5B !important;
    transform: translateY(-2px);
    box-shadow: 0 7px 17px rgba(11, 100, 119, 0.25) !important;
}

.stButton > button:active,
.stDownloadButton > button:active,
[data-testid="stFormSubmitButton"] button:active {
    transform: translateY(0) scale(.98);
}

.stButton > button:focus-visible,
.stDownloadButton > button:focus-visible,
[data-testid="stFormSubmitButton"] button:focus-visible,
[data-testid="stLinkButton"] a:focus-visible {
    outline: 3px solid #70C9D4 !important;
    outline-offset: 3px !important;
}

/* Main page navigation: visible active state and hover */
div[data-testid="stRadio"] div[role="radiogroup"] {
    gap: 7px !important;
    background: #E7EFF0 !important;
    border: 1px solid #D8E5E6 !important;
    border-radius: 14px !important;
    padding: 7px !important;
}
div[data-testid="stRadio"] div[role="radiogroup"] label {
    border: 1px solid transparent !important;
    border-radius: 10px !important;
    padding: 8px 13px !important;
    transition: all .2s ease !important;
    cursor: pointer !important;
}
div[data-testid="stRadio"] div[role="radiogroup"] label:hover {
    background: #CDE8EA !important;
    border-color: #A8D9DF !important;
}
div[data-testid="stRadio"] div[role="radiogroup"] label[data-checked="true"] {
    background: linear-gradient(135deg, #092C3E, #0B6477) !important;
    border-color: #0B6477 !important;
    box-shadow: 0 3px 9px rgba(9, 44, 62, .18) !important;
}
div[data-testid="stRadio"] div[role="radiogroup"] label[data-checked="true"] p,
div[data-testid="stRadio"] div[role="radiogroup"] label[data-checked="true"] div {
    color: #FFFFFF !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 7px;
    background: #E7EFF0;
    border-radius: 12px;
    padding: 6px;
}
.stTabs [data-baseweb="tab"] {
    background: #E7EFF0 !important;
    border: 1px solid transparent !important;
    border-radius: 9px 9px 7px 7px !important;
    padding: 9px 16px !important;
    transition: all .2s ease !important;
}
.stTabs [data-baseweb="tab"]:hover {
    background: #CDE8EA !important;
    border-color: #A8D9DF !important;
}
.stTabs [data-baseweb="tab"][aria-selected="true"] {
    background: #0B6477 !important;
    color: #FFFFFF !important;
    border-color: #0B6477 !important;
}
.stTabs [data-baseweb="tab"][aria-selected="true"] p {
    color: #FFFFFF !important;
}

/* Segmented controls */
[data-testid="stSegmentedControl"] {
    background: #E7EFF0 !important;
    border: 1px solid #D8E5E6 !important;
    border-radius: 11px !important;
    padding: 4px !important;
}
[data-testid="stSegmentedControl"] button {
    border-radius: 8px !important;
    transition: all .2s ease !important;
}
[data-testid="stSegmentedControl"] button[aria-pressed="true"] {
    background: #0B6477 !important;
    color: #FFFFFF !important;
    box-shadow: 0 2px 7px rgba(11, 100, 119, .2) !important;
}
[data-testid="stSegmentedControl"] button:hover {
    background: #CDE8EA !important;
}

/* Sliders and their active track */
.stSlider [data-baseweb="slider"] [role="slider"] {
    background: #0B6477 !important;
    border: 2px solid #FFFFFF !important;
    box-shadow: 0 0 0 2px #0B6477 !important;
}
.stSlider [data-baseweb="slider"] > div > div {
    background: #0B6477 !important;
}

/* Checkboxes, radio choices and select controls */
.stCheckbox label, .stRadio label, [data-testid="stSelectbox"] label {
    cursor: pointer !important;
}
[data-testid="stSelectbox"] [role="combobox"],
[data-testid="stMultiSelect"] [role="combobox"] {
    background: #FFFFFF !important;
    border: 1px solid #B8D0D4 !important;
    border-radius: 9px !important;
}
[data-testid="stSelectbox"] [role="combobox"]:hover,
[data-testid="stMultiSelect"] [role="combobox"]:hover {
    border-color: #0B6477 !important;
    box-shadow: 0 0 0 2px rgba(11, 100, 119, .10) !important;
}

/* Expanders and clickable containers */
.streamlit-expanderHeader {
    background: #EAF3F4 !important;
    border: 1px solid #D5E6E8 !important;
    border-radius: 10px !important;
    transition: background .2s ease !important;
}
.streamlit-expanderHeader:hover {
    background: #D6EBED !important;
}

/* Download button gets a slightly distinct visual cue */
.stDownloadButton > button {
    background: linear-gradient(135deg, #176B59 0%, #239477 100%) !important;
    border-color: #176B59 !important;
}
.stDownloadButton > button:hover {
    background: linear-gradient(135deg, #105344 0%, #176B59 100%) !important;
}

/* Disabled controls should look disabled */
.stButton > button:disabled,
.stDownloadButton > button:disabled {
    opacity: .48 !important;
    cursor: not-allowed !important;
    transform: none !important;
    box-shadow: none !important;
}

</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    if DATA.exists():
        d = pd.read_csv(DATA)
        if {"tahun","produksi_teri_ton","produksi_tongkol_komo_ton","indeks_teri","indeks_tongkol_komo"}.issubset(d.columns):
            return d.sort_values("tahun")
    if RAW_T.exists() and RAW_K.exists():
        t,k = pd.read_csv(RAW_T),pd.read_csv(RAW_K)
        t["Kelompok Ikan"]=t["Kelompok Ikan"].astype(str).str.strip().str.upper()
        k["Jenis Ikan"]=k["Jenis Ikan"].astype(str).str.strip().str.upper()
        t=t[t["Kelompok Ikan"]=="TERI"]; k=k[k["Jenis Ikan"]=="TONGKOL KOMO"]
        ta=t.groupby("tahun",as_index=False)["Volume (ton)"].sum().rename(columns={"Volume (ton)":"produksi_teri_ton"})
        ka=k.groupby("tahun",as_index=False)["Volume (ton)"].sum().rename(columns={"Volume (ton)":"produksi_tongkol_komo_ton"})
        d=ta.merge(ka,on="tahun")
        d["indeks_teri"]=d.produksi_teri_ton/d.produksi_teri_ton.max()
        d["indeks_tongkol_komo"]=d.produksi_tongkol_komo_ton/d.produksi_tongkol_komo_ton.max()
        return d.sort_values("tahun")
    raise FileNotFoundError("Dataset tidak ditemukan. Salin folder data/ dari paket proyek awal.")

def rhs(t,y,p):
    N,P=np.maximum(y,0)
    f=p["a"]*N/(p["h"]+N)
    return [p["r"]*N*(1-N/p["K"])-f*P,p["e"]*f*P-p["m"]*P]

def run_model(p,N0,P0,span):
    tt=np.linspace(0,span,401)
    s=solve_ivp(lambda t,y:rhs(t,y,p),(0,span),[N0,P0],t_eval=tt,rtol=1e-8,atol=1e-10)
    if not s.success: raise RuntimeError(s.message)
    return s

def section(k,title,desc):
    st.markdown(f'<div class="kicker">{k}</div>',unsafe_allow_html=True)
    st.subheader(title)
    st.markdown(f'<p class="lead">{desc}</p>',unsafe_allow_html=True)

try:
    df=load_data()
except Exception as e:
    st.error(f"Data belum dapat dimuat: {e}"); st.stop()
# HEADER WEBSITE
st.markdown("""
<div class="site-header">
    <div class="site-brand">
        <div class="site-brand-icon">🌊</div>
        <div>
            <div class="site-brand-title">
                MARINE ECOLOGY EXPLORER
            </div>
            <div class="site-brand-subtitle">
                Dinamika predator–mangsa · Laut Jawa · WPPNRI 712
            </div>
        </div>
    </div>
    <div class="site-header-tag">
        RESEARCH & DATA PORTAL · 2019–2025
    </div>
</div>
""", unsafe_allow_html=True)
nav=st.radio("Navigasi",["Beranda","Spesies","Data perikanan","Simulasi","Wawasan ekologi","Referensi"],horizontal=True,label_visibility="collapsed")
last=df.iloc[-1]
if nav=="Beranda":
    st.markdown(f"""<div class="hero"><div class="eyebrow">Marine ecology · WPPNRI 712 · {int(df.tahun.min())}–{int(df.tahun.max())}</div><h1>Membaca dinamika kehidupan di Laut Jawa</h1><p>Jelajahi data produksi perikanan dan simulasi hubungan ekologis ikan teri dengan tongkol komo menggunakan model predator–mangsa Rosenzweig–MacArthur.</p><span class="pill">Predator–prey dynamics</span><span class="pill">Holling type II</span><span class="pill">Data KKP</span></div>""",unsafe_allow_html=True)
    a,b,c=st.columns([1,1,1.15])
    with a:
        st.image(str(ASSET/"teri.jpg"),use_container_width=True); st.caption("Ikan teri · komponen mangsa dalam kerangka model")
    with b:
        st.image(str(ASSET/"tongkol_komo.jpg"),use_container_width=True); st.caption("Tongkol komo · komponen predator dalam kerangka model")
    with c:
        st.image(str(ASSET/"peta_wpp712.png"),use_container_width=True); st.caption("Peta wilayah kajian yang disediakan")
    x1,x2,x3,x4=st.columns(4)
    x1.metric("Produksi teri · 2025",f"{last.produksi_teri_ton:,.0f} ton")
    x2.metric("Produksi tongkol · 2025",f"{last.produksi_tongkol_komo_ton:,.0f} ton")
    x3.metric("Rentang data",f"{int(df.tahun.min())}–{int(df.tahun.max())}")
    x4.metric("Observasi",f"{len(df)} tahun")
    section("Mulai menjelajah","Satu ekosistem, banyak cerita","Website ini menggabungkan data perikanan, konsep ekologi, dan simulasi matematis. Pilih bagian melalui navigasi di atas.")
    cols=st.columns(3)
    for col,(title,desc) in zip(cols,[("Kenali spesies","Pelajari peran ikan teri dan tongkol komo dalam kerangka konseptual."),("Telusuri data","Bandingkan pola produksi tangkapan dari tahun ke tahun."),("Eksplorasi model","Ubah parameter dan amati respons model predator–mangsa.")]):
        with col: st.markdown(f'<div class="card"><div class="kicker">{title}</div><p>{desc}</p></div>',unsafe_allow_html=True)
    st.markdown('<div class="fact"><strong>Catatan ilmiah:</strong> Produksi tangkapan bukan biomassa atau kelimpahan. N dan P pada simulasi merupakan indeks relatif, bukan ton atau jumlah individu.</div>',unsafe_allow_html=True)

elif nav=="Spesies":
    section("Objek kajian","Dua ikan dalam satu kerangka ekologi","Kenali kelompok ikan yang menjadi fokus penelitian dan batas interpretasi hubungan predator–mangsa.")
    a,b=st.columns(2,gap="large")
    with a:
        st.image(str(ASSET/"teri.jpg"),use_container_width=True)
        st.markdown("### Ikan teri")
        st.markdown("**Komponen mangsa · N**")
        st.write("Data teri diagregasi dari semua baris berlabel `Kelompok Ikan = TERI`. Agregasi kelompok komoditas tidak selalu berarti satu spesies yang sama sepanjang periode.")
        st.markdown('<div class="card"><b>Peran dalam model</b><p>Pertumbuhan komponen mangsa direpresentasikan oleh laju pertumbuhan intrinsik dan daya dukung pada skala indeks.</p></div>',unsafe_allow_html=True)
    with b:
        st.image(str(ASSET/"tongkol_komo.jpg"),use_container_width=True)
        st.markdown("### Tongkol komo")
        st.markdown("**Komponen predator · P**")
        st.write("Tongkol komo (*Euthynnus affinis*) merupakan ikan pelagis pemakan berbagai jenis ikan. Literatur diet dari wilayah lain melaporkan ikan sebagai komponen penting pakan.")
        st.markdown('<div class="card"><b>Peran dalam model</b><p>Respons pemangsaan disederhanakan dengan fungsi Holling tipe II, yang memiliki efek kejenuhan.</p></div>',unsafe_allow_html=True)
    st.markdown('<div class="fact"><strong>Batas bukti:</strong> Hubungan teri–tongkol komo disajikan sebagai kerangka konseptual. Referensi diet dari wilayah lain tidak membuktikan predasi langsung terhadap kelompok teri pada seluruh WPPNRI 712.</div>',unsafe_allow_html=True)


elif nav=="Data perikanan":
    section(
        "Data & pola temporal",
        "Produksi perikanan 2019–2025",
        "Data produksi tahunan ditampilkan dengan dua sumbu agar perubahan kedua kelompok ikan dapat dibaca."
    )

    # =====================================================
    # PENGANTAR DATA
    # =====================================================
    st.markdown("""
    <div class="fact">
        <strong>Tentang data:</strong>
        Grafik memperlihatkan perubahan produksi ikan teri dan tongkol komo
        di WPPNRI 712 selama 2019–2025. Kedua kelompok ikan menggunakan
        sumbu vertikal berbeda karena skala produksinya berbeda.
    </div>
    """, unsafe_allow_html=True)

    # =====================================================
    # GRAFIK PRODUKSI TAHUNAN
    # =====================================================
    st.markdown("### Tren produksi tahunan")

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df.tahun,
            y=df.produksi_teri_ton,
            mode="lines+markers",
            name="Ikan teri",
            line=dict(
                color="#168C8C",
                width=3
            ),
            marker=dict(
                size=9,
                color="#168C8C",
                line=dict(
                    color="#FFFFFF",
                    width=1.5
                )
            ),
            hovertemplate=(
                "Tahun: %{x}<br>"
                "Produksi teri: %{y:,.2f} ton"
                "<extra></extra>"
            )
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df.tahun,
            y=df.produksi_tongkol_komo_ton,
            mode="lines+markers",
            name="Tongkol komo",
            line=dict(
                color="#C49A45",
                width=3
            ),
            marker=dict(
                size=9,
                color="#C49A45",
                line=dict(
                    color="#FFFFFF",
                    width=1.5
                )
            ),
            yaxis="y2",
            hovertemplate=(
                "Tahun: %{x}<br>"
                "Produksi tongkol komo: %{y:,.2f} ton"
                "<extra></extra>"
            )
        )
    )

    fig.update_layout(
        template="plotly_white",
        height=470,

        title=dict(
            text="Perbandingan Produksi Ikan Teri dan Tongkol Komo",
            font=dict(
                color="#173746",
                size=18
            ),
            x=0.02
        ),

        # Background grafik
        paper_bgcolor="#F3F7F7",
        plot_bgcolor="#FFFFFF",

        # Font keseluruhan
        font=dict(
            family="Arial, sans-serif",
            color="#173746",
            size=12
        ),

        # Sumbu horizontal
        xaxis=dict(
            title="Tahun",
            color="#294957",
            title_font=dict(color="#173746"),
            tickfont=dict(color="#536875"),
            gridcolor="#E5ECEC",
            zerolinecolor="#D5E0E0",
            showline=True,
            linecolor="#C9D8DB",
            dtick=1
        ),

        # Sumbu vertikal kiri
        yaxis=dict(
            title="Produksi teri (ton)",
            color="#168C8C",
            title_font=dict(color="#168C8C"),
            tickfont=dict(color="#536875"),
            gridcolor="#E5ECEC",
            zerolinecolor="#D5E0E0",
            showline=True,
            linecolor="#C9D8DB",
            rangemode="tozero"
        ),

        # Sumbu vertikal kanan
        yaxis2=dict(
            title="Produksi tongkol komo (ton)",
            overlaying="y",
            side="right",
            color="#9C7027",
            title_font=dict(color="#9C7027"),
            tickfont=dict(color="#536875"),
            showgrid=False,
            zeroline=False,
            rangemode="tozero"
        ),

        # Legenda
        legend=dict(
            orientation="h",
            y=1.13,
            x=0,
            font=dict(
                color="#294957",
                size=12
            ),
            bgcolor="rgba(255,255,255,0.9)"
        ),

        hovermode="x unified",

        margin=dict(
            l=75,
            r=85,
            t=105,
            b=55
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "responsive": True
        }
    )

    # =====================================================
    # TABEL DATA
    # =====================================================
    st.markdown("### Tabel produksi dan indeks relatif")

    show = df[
        [
            "tahun",
            "produksi_teri_ton",
            "produksi_tongkol_komo_ton",
            "indeks_teri",
            "indeks_tongkol_komo"
        ]
    ].rename(
        columns={
            "tahun": "Tahun",
            "produksi_teri_ton": "Produksi teri (ton)",
            "produksi_tongkol_komo_ton": "Produksi tongkol komo (ton)",
            "indeks_teri": "Indeks teri",
            "indeks_tongkol_komo": "Indeks tongkol komo"
        }
    )

    st.dataframe(
        show,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Tahun": st.column_config.NumberColumn(
                "Tahun",
                format="%d"
            ),
            "Produksi teri (ton)": st.column_config.NumberColumn(
                "Produksi teri (ton)",
                format="%.2f"
            ),
            "Produksi tongkol komo (ton)": st.column_config.NumberColumn(
                "Produksi tongkol komo (ton)",
                format="%.2f"
            ),
            "Indeks teri": st.column_config.NumberColumn(
                "Indeks teri",
                format="%.3f"
            ),
            "Indeks tongkol komo": st.column_config.NumberColumn(
                "Indeks tongkol komo",
                format="%.3f"
            )
        }
    )

    # =====================================================
    # FAKTA / TRIVIA
    # =====================================================
    st.markdown("""
    <div class="fact">
        <strong>TAHUKAH KAMU?</strong><br>
        Indeks relatif diperoleh dengan membagi produksi tahunan
        dengan produksi maksimum pada seri yang sama.
        Nilai 1 menandai tahun produksi tertinggi dalam rentang data,
        bukan jumlah ikan di laut atau biomassa populasi.
    </div>
    """, unsafe_allow_html=True)

    # =====================================================
    # EKSPOR DATA
    # =====================================================
    st.markdown("### Unduh data penelitian")

    with st.expander("Bagaimana data diolah?"):

        st.markdown("""
        **Agregasi ikan teri**

        Seluruh baris dengan kategori `Kelompok Ikan = TERI`
        dijumlahkan berdasarkan tahun.

        **Agregasi tongkol komo**

        Baris dengan kategori `Jenis Ikan = TONGKOL KOMO`
        dijumlahkan berdasarkan tahun.

        **Perhitungan indeks relatif**

        Produksi tahunan dibagi dengan nilai produksi maksimum
        pada seri masing-masing kelompok ikan.
        """)

        st.caption(
            "Indeks kedua kelompok ikan dihitung secara terpisah. "
            "Oleh karena itu, indeks tidak menunjukkan perbandingan "
            "jumlah individu antara kedua kelompok ikan."
        )

        st.download_button(
            "⬇ Unduh tabel data CSV",
            df.to_csv(index=False).encode("utf-8-sig"),
            "produksi_indeks_wpp712.csv",
            "text/csv",
            use_container_width=True
        )

elif nav=="Simulasi":
    section(
        "Laboratorium model",
        "Eksplorasi predator–mangsa",
        "Geser parameter untuk melihat bagaimana dinamika teoritis berubah. "
        "Hasil simulasi bukan estimasi biomassa atau prediksi stok."
    )

    # =====================================================
    # CATATAN PARAMETER
    # =====================================================
    st.markdown("""
    <div class="fact">
        <strong>Catatan parameter:</strong>
        r, K, a, h, dan e merupakan skenario ilustratif.
        m = 1,13 tahun⁻¹ merupakan nilai pembanding dari
        Chodrijah et al. (2013), bukan estimasi mortalitas terkini.
    </div>
    """, unsafe_allow_html=True)

    # =====================================================
    # INPUT PARAMETER
    # =====================================================
    a, b = st.columns(2)

    with a:
        st.markdown("#### Mangsa · ikan teri")

        r = st.slider(
            "r · pertumbuhan intrinsik (tahun⁻¹)",
            0.10, 1.50, 0.60, 0.05
        )

        K = st.slider(
            "K · daya dukung pada skala indeks",
            1.01, 2.00, 1.25, 0.01
        )

        h = st.slider(
            "h · setengah kejenuhan (indeks)",
            0.05, 1.50, 0.40, 0.05
        )

    with b:
        st.markdown("#### Predator · tongkol komo")

        attack = st.slider(
            "a · koefisien serangan maksimum (tahun⁻¹)",
            0.50, 8.00, 4.00, 0.10
        )

        e = st.slider(
            "e · efisiensi konversi",
            0.05, 0.90, 0.50, 0.01
        )

        m = st.slider(
            "m · mortalitas alami (tahun⁻¹)",
            0.10, 2.00, 1.13, 0.01
        )

    # =====================================================
    # MENJALANKAN MODEL
    # =====================================================
    p = {
        "r": r,
        "K": K,
        "a": attack,
        "h": h,
        "e": e,
        "m": m
    }

    N0 = float(df.iloc[0].indeks_teri)
    P0 = float(df.iloc[0].indeks_tongkol_komo)

    try:
        sol = run_model(
            p,
            N0,
            P0,
            float(df.tahun.max() - df.tahun.min())
        )

    except Exception as ex:
        st.error(f"Simulasi gagal: {ex}")
        st.stop()

    sim_year = df.tahun.min() + sol.t

    # =====================================================
    # INDIKATOR SIMULASI
    # =====================================================
    st.markdown("### Ringkasan kondisi simulasi")

    q1, q2, q3 = st.columns(3)

    q1.metric(
        "Kondisi awal N₀",
        f"{N0:.3f}"
    )

    q2.metric(
        "Kondisi awal P₀",
        f"{P0:.3f}"
    )

    q3.metric(
        "Syarat e × a > m",
        "Terpenuhi" if e * attack > m else "Tidak terpenuhi"
    )

    # =====================================================
    # INTERPRETASI MATEMATIS
    # =====================================================
    if e * attack > m:
        st.info(
            "Syarat matematis dasar kemungkinan koeksistensi interior "
            "terpenuhi; ini bukan bukti koeksistensi aktual."
        )
    else:
        st.warning(
            "e × a ≤ m: pada model dasar ini, respons predasi maksimum "
            "tidak cukup mengimbangi mortalitas predator."
        )

    # =====================================================
    # GRAFIK DINAMIKA POPULASI
    # =====================================================
    st.markdown("### Dinamika populasi teoritis")

    f = go.Figure()

    f.add_trace(
        go.Scatter(
            x=sim_year,
            y=sol.y[0],
            name="N · indeks model teri",
            line=dict(color="#168C8C", width=3),
            mode="lines"
        )
    )

    f.add_trace(
        go.Scatter(
            x=sim_year,
            y=sol.y[1],
            name="P · indeks model tongkol",
            line=dict(color="#C49A45", width=3),
            mode="lines"
        )
    )

    f.add_trace(
        go.Scatter(
            x=df.tahun,
            y=df.indeks_teri,
            mode="markers",
            name="Indeks produksi teri",
            marker=dict(
                color="#092C3E",
                symbol="circle-open",
                size=9,
                line=dict(width=2)
            )
        )
    )

    f.add_trace(
        go.Scatter(
            x=df.tahun,
            y=df.indeks_tongkol_komo,
            mode="markers",
            name="Indeks produksi tongkol",
            marker=dict(
                color="#9C7027",
                symbol="square-open",
                size=9,
                line=dict(width=2)
            )
        )
    )

    f.update_layout(
        template="plotly_white",
        height=460,

        title=dict(
            text="Perbandingan Dinamika Mangsa dan Predator",
            font=dict(
                color="#173746",
                size=18
            ),
            x=0.02
        ),

        xaxis=dict(
            title="Tahun",
            color="#294957",
            title_font=dict(color="#173746"),
            tickfont=dict(color="#536875"),
            gridcolor="#E5ECEC",
            zerolinecolor="#D5E0E0",
            showline=True,
            linecolor="#C9D8DB"
        ),

        yaxis=dict(
            title="Indeks relatif",
            color="#294957",
            title_font=dict(color="#173746"),
            tickfont=dict(color="#536875"),
            gridcolor="#E5ECEC",
            zerolinecolor="#D5E0E0",
            rangemode="tozero",
            showline=True,
            linecolor="#C9D8DB"
        ),

        legend=dict(
            orientation="h",
            y=1.15,
            x=0,
            font=dict(
                color="#294957",
                size=11
            ),
            bgcolor="rgba(255,255,255,0.9)"
        ),

        paper_bgcolor="#F3F7F7",
        plot_bgcolor="#FFFFFF",

        font=dict(
            family="Arial, sans-serif",
            color="#173746",
            size=12
        ),

        hovermode="x unified",

        margin=dict(
            l=60,
            r=30,
            t=105,
            b=55
        )
    )

    st.plotly_chart(
        f,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "responsive": True
        }
    )

    # =====================================================
    # DIAGRAM FASE
    # =====================================================
    st.markdown("### Diagram fase")
    st.caption(
        "Diagram fase menggambarkan lintasan perubahan indeks mangsa "
        "dan predator selama simulasi."
    )

    phase = go.Figure()

    phase.add_trace(
        go.Scatter(
            x=sol.y[0],
            y=sol.y[1],
            mode="lines",
            name="Lintasan simulasi",
            line=dict(
                color="#168C8C",
                width=3
            ),
            hovertemplate=(
                "Mangsa (N): %{x:.3f}<br>"
                "Predator (P): %{y:.3f}"
                "<extra></extra>"
            )
        )
    )

    # Titik awal simulasi
    phase.add_trace(
        go.Scatter(
            x=[sol.y[0][0]],
            y=[sol.y[1][0]],
            mode="markers",
            name="Titik awal",
            marker=dict(
                color="#C49A45",
                size=11,
                symbol="circle",
                line=dict(
                    color="#FFFFFF",
                    width=2
                )
            )
        )
    )

    # Titik akhir simulasi
    phase.add_trace(
        go.Scatter(
            x=[sol.y[0][-1]],
            y=[sol.y[1][-1]],
            mode="markers",
            name="Titik akhir",
            marker=dict(
                color="#0B6477",
                size=11,
                symbol="diamond",
                line=dict(
                    color="#FFFFFF",
                    width=2
                )
            )
        )
    )

    phase.update_layout(
        template="plotly_white",
        height=390,

        title=dict(
            text="Lintasan Interaksi Predator–Mangsa",
            font=dict(
                color="#173746",
                size=18
            ),
            x=0.02
        ),

        xaxis=dict(
            title="N · indeks mangsa (ikan teri)",
            color="#294957",
            title_font=dict(color="#173746"),
            tickfont=dict(color="#536875"),
            gridcolor="#E5ECEC",
            zerolinecolor="#D5E0E0",
            rangemode="tozero"
        ),

        yaxis=dict(
            title="P · indeks predator (tongkol komo)",
            color="#294957",
            title_font=dict(color="#173746"),
            tickfont=dict(color="#536875"),
            gridcolor="#E5ECEC",
            zerolinecolor="#D5E0E0",
            rangemode="tozero"
        ),

        legend=dict(
            orientation="h",
            y=1.12,
            x=0,
            font=dict(color="#294957", size=11)
        ),

        paper_bgcolor="#F3F7F7",
        plot_bgcolor="#FFFFFF",

        font=dict(
            family="Arial, sans-serif",
            color="#173746",
            size=12
        ),

        margin=dict(
            l=75,
            r=30,
            t=90,
            b=65
        )
    )

    st.plotly_chart(
        phase,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "responsive": True
        }
    )

    # =====================================================
    # UNDUH HASIL SIMULASI
    # =====================================================
    st.markdown("### Ekspor hasil simulasi")

    result = pd.DataFrame({
        "tahun_simulasi": sim_year,
        "N_teri_indeks": sol.y[0],
        "P_tongkol_indeks": sol.y[1]
    })

    st.download_button(
        "⬇ Unduh hasil simulasi CSV",
        result.to_csv(index=False).encode("utf-8-sig"),
        "hasil_simulasi_wpp712.csv",
        "text/csv",
        use_container_width=True
    )

    # =====================================================
    # PENJELASAN MODEL
    # =====================================================
    with st.expander("📘 Persamaan dan arti parameter"):

        st.markdown("#### Persamaan Lotka–Volterra termodifikasi")

        st.latex(
            r"\frac{dN}{dt}=rN\left(1-\frac{N}{K}\right)"
            r"-\frac{aN}{h+N}P"
        )

        st.latex(
            r"\frac{dP}{dt}=e\frac{aN}{h+N}P-mP"
        )

        st.markdown("""
        **Keterangan parameter:**

        - **N** = indeks mangsa (ikan teri).
        - **P** = indeks predator (tongkol komo).
        - **r** = laju pertumbuhan intrinsik mangsa.
        - **K** = daya dukung lingkungan pada skala indeks.
        - **a** = koefisien serangan predator.
        - **h** = konstanta setengah kejenuhan.
        - **e** = efisiensi konversi mangsa menjadi predator.
        - **m** = mortalitas alami predator.
        """)

        st.markdown("""
        **Catatan interpretasi:**

        Model menggunakan respons fungsional Holling tipe II.
        Indeks model merupakan variabel relatif, bukan jumlah individu
        maupun biomassa aktual ikan di perairan.
        """)

        st.caption(
            "K pada model logistik tidak sama dengan koefisien "
            "pertumbuhan von Bertalanffy (K_VB)."
        )

elif nav=="Wawasan ekologi":
    section("Baca & pahami","Catatan kecil untuk membaca ekologi","Gunakan insight berikut untuk memahami apa yang dapat dan tidak dapat disimpulkan dari data dan simulasi.")
    trivia=[
        ("01 · Produksi bukan populasi","Produksi tangkapan dipengaruhi ketersediaan ikan, upaya penangkapan, alat tangkap, lokasi, musim, dan pelaporan. Kenaikan produksi tidak otomatis berarti populasi di laut meningkat."),
        ("02 · Predator dapat bersifat generalis","Tongkol komo memakan berbagai jenis ikan. Model dua kelompok ini menyederhanakan jejaring makanan yang sebenarnya jauh lebih kompleks."),
        ("03 · Ada efek kejenuhan","Pada respons Holling tipe II, konsumsi predator tidak naik tanpa batas saat mangsa makin melimpah karena waktu penanganan mangsa membatasi laju konsumsi."),
        ("04 · Parameter harus sebanding","Nilai parameter dari lokasi dan periode berbeda hanya layak digunakan sebagai pembanding dengan menyatakan perbedaan konteks dan satuannya."),
        ("05 · Simulasi bukan ramalan stok","Model ini merupakan eksplorasi teoretis berbasis indeks relatif dan parameter skenario, bukan estimasi biomassa atau prediksi tangkapan.")
    ]
    for title,body in trivia: st.markdown(f'<div class="card"><div class="kicker">{title}</div><p>{body}</p></div>',unsafe_allow_html=True)
    st.markdown("### Peta wilayah kajian")
    st.image(str(ASSET/"peta_wpp712.png"),use_container_width=True,caption="Peta yang disediakan pengguna untuk konteks visual wilayah kajian.")
    st.markdown('<div class="fact"><strong>Catatan peta:</strong> Gambar digunakan sebagai ilustrasi konteks lokasi, bukan layer GIS untuk pengukuran koordinat atau batas resmi WPP.</div>',unsafe_allow_html=True)

else:
    section("Sumber ilmiah","Daftar pustaka & bacaan lanjutan","Referensi dari file daftar pustaka proyek. DOI ditautkan jika tersedia pada sumber yang diunggah.")
    refs=[
    ("Ahmed, Q., Yousuf, F., Sarfraz, M., Ali, Q. M., Balkhour, M., Safi, S. Z., & Ashraf, M. A. (2015). Euthynnus affinis (little tuna): Fishery, bionomics, seasonal elemental variations, health risk assessment and conservational management. Frontiers in Life Science, 8(1), 71–96.","https://doi.org/10.1080/21553769.2014.961617","Kajian biologi, perikanan, dan diet tongkol komo."),
    ("Burhanuddin, Martosewojo, S., & Hutomo, M. (1975). A preliminary study on the growth and food of Stolephorus spp. from the Jakarta Bay. Marine Research in Indonesia, 14, 1–30.","https://doi.org/10.14203/mri.v14i0.340","Pertumbuhan dan makanan Stolephorus di Teluk Jakarta."),
    ("Chodrijah, U., Hidayat, T., & Noegroho, T. (2013). Estimasi parameter populasi ikan tongkol komo (Euthynnus affinis) di perairan Laut Jawa. BAWAL: Widya Riset Perikanan Tangkap, 5(3), 167–174.","https://doi.org/10.15578/bawal.5.3.2013.167-174","Sumber mortalitas alami pembanding m = 1,13 tahun⁻¹."),
    ("Mardlijah, S., Pane, A. R. P., Fauzi, M., Yusuf, H. N., Widiyastuti, H., Herlisman, Herlisman, Zamroni, A., Noegroho, T., Hufiadi, & Wagiyo, K. (2022). The fishing grounds and the exploitation status of kawakawa (Euthynnus affinis) in Java Sea, Indonesia. HAYATI Journal of Biosciences, 29(2), 255–265.","https://doi.org/10.4308/hjb.29.2.255-265","Daerah penangkapan dan status eksploitasi tongkol komo di Laut Jawa."),
    ("Mulya, M. B., Jhon, A. H., & Harahap, Z. A. (2021). Population dynamics of anchovy pekto (Stolephorus waitei) in the waters of Malacca Strait, North Sumatra, Indonesia. Biodiversitas, 22(7), 2693–2698.","https://doi.org/10.13057/biodiv/d220718","Pembanding dinamika populasi teri dari Selat Malaka."),
    ("Pulungan, A., Kamal, M. M., & Zairion. (2022). Parameter populasi dan rasio potensi pemijahan ikan tongkol komo (Euthynnus affinis, Cantor 1849) di Laut Jawa sebelah utara Jawa Timur. Jurnal Penelitian Perikanan Indonesia, 28(3), 135–146.","","Parameter populasi dan rasio potensi pemijahan tongkol komo di Laut Jawa."),
    ("Sulistyowati, B. I., Wijayanto, D., Hartoko, A., & Purnomo, P. W. (2026). Population dynamics of Encrasicholina devisi and Stolephorus insularis (Teleostei: Engraulidae) in Tegal Waters, Indonesia. Biodiversitas, 27(3).","https://doi.org/10.13057/biodiv/d270319","Dinamika populasi ikan teri di perairan Tegal."),
    ("Beay, L. K., Suryanto, A., Darti, I., & Trisilowati. (2020). Hopf bifurcation and stability analysis of the Rosenzweig-MacArthur predator-prey model with stage-structure in prey. Mathematical Biosciences and Engineering, 17(4), 4080–4097.","https://doi.org/10.3934/mbe.2020226","Analisis kestabilan model Rosenzweig–MacArthur."),
    ("Dawes, J. H. P., & Souza, M. O. (2013). A derivation of Holling's type I, II and III functional responses in predator-prey systems. Journal of Theoretical Biology, 327, 11–22.","https://doi.org/10.1016/j.jtbi.2013.02.017","Dasar respons fungsional Holling."),
    ("Rosenzweig, M. L., & MacArthur, R. H. (1963). Graphical representation and stability conditions of predator-prey interactions. The American Naturalist, 97(895), 209–223.","https://doi.org/10.1086/282272","Artikel dasar model Rosenzweig–MacArthur."),
    ("Stollenwerk, N., Aguiar, M., & Kooi, B. W. (2022). Modelling Holling type II functional response in deterministic and stochastic food chain models with mass conservation. Ecological Complexity.","https://doi.org/10.1016/j.ecocom.2022.100982","Pemodelan respons Holling tipe II."),
    ("Volterra, V. (1926). Fluctuations in the abundance of a species considered mathematically. Nature, 118, 558–560.","https://doi.org/10.1038/118558a0","Fondasi matematis dinamika predator–mangsa.")
    ]
    for citation,url,note in refs:
        link=f'<a href="{url}" target="_blank" rel="noopener">Buka DOI ↗</a>' if url else '<span class="small">DOI tidak tercantum pada file referensi.</span>'
        st.markdown(f'<div class="ref"><p>{citation}</p><p class="small">{note}</p><p>{link}</p></div>',unsafe_allow_html=True)
    st.caption("Metadata ditampilkan mengikuti file referensi yang diunggah. Audit kembali ejaan, kelengkapan metadata, dan akses artikel sebelum penyerahan.")
    rp=ROOT/"Daftar_Pustaka.txt"
    if rp.exists(): st.download_button("Unduh daftar pustaka (.txt)",rp.read_bytes(),"Daftar_Pustaka.txt","text/plain")

st.markdown("---")
st.markdown('<span class="small">MARINE ECOLOGY EXPLORER · PROYEK AKADEMIK · WPPNRI 712 · 2019–2025</span>',unsafe_allow_html=True)

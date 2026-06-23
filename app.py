import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Engineering Toolkit", layout="wide", page_icon="⚙️")

# Custom CSS
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stMetric { background-color: #1c1f26; padding: 15px; border-radius: 10px; border-left: 3px solid #e63946; }
    .stTabs [data-baseweb="tab-list"] { gap: 24px; }
    .stTabs [data-baseweb="tab"] { font-size: 16px; font-weight: 600; }
    h1 { color: #e63946; }
    h2 { color: #ffffff; }
    </style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/ios/100/e63946/engineering.png", width=60)
    st.title("Engineering Toolkit")
    st.caption("Built by Aditya — DTU '28")
    st.markdown("---")
    st.markdown("### About")
    st.info("A one-stop tool for mechanical engineers — convert units instantly and explore material properties with visual comparisons.")
    st.markdown("---")
    st.markdown("**Categories supported:**")
    st.markdown("- Pressure\n- Force\n- Length\n- Temperature\n- Stress")
    st.markdown("**Materials database:**")
    st.markdown("12 engineering materials with 6 properties each")

# Main tabs
tab1, tab2, tab3 = st.tabs(["⚙️ Unit Converter", "🔬 Material Database", "📊 Compare Materials"])

# ── TAB 1: Unit Converter ──────────────────────────────────────────
with tab1:
    st.header("Unit Converter")
    st.caption("Select a category, enter a value, and see all conversions instantly.")

    col1, col2 = st.columns([1, 2])

    with col1:
        category = st.selectbox("Category", ["Pressure", "Force", "Length", "Temperature", "Stress"])
        value = st.number_input("Enter value", value=1.0, format="%.4f")

        if category == "Pressure":
            unit = st.selectbox("Convert from", ["Pa", "MPa", "kPa", "psi", "bar"])
        elif category == "Force":
            unit = st.selectbox("Convert from", ["N", "kN", "lbf", "kgf"])
        elif category == "Length":
            unit = st.selectbox("Convert from", ["mm", "cm", "m", "inch", "ft"])
        elif category == "Temperature":
            unit = st.selectbox("Convert from", ["Celsius", "Fahrenheit", "Kelvin"])
        elif category == "Stress":
            unit = st.selectbox("Convert from", ["Pa", "MPa", "kPa", "psi"])

    with col2:
        st.subheader("Results")

        if category == "Pressure":
            if unit == "Pa":    base = value
            elif unit == "MPa": base = value * 1e6
            elif unit == "kPa": base = value * 1e3
            elif unit == "psi": base = value * 6894.76
            elif unit == "bar": base = value * 1e5
            c1, c2, c3 = st.columns(3)
            c1.metric("Pa",  f"{base:.4f}")
            c2.metric("kPa", f"{base/1e3:.4f}")
            c3.metric("MPa", f"{base/1e6:.4f}")
            c1.metric("psi", f"{base/6894.76:.4f}")
            c2.metric("bar", f"{base/1e5:.4f}")

        elif category == "Force":
            if unit == "N":     base = value
            elif unit == "kN":  base = value * 1000
            elif unit == "lbf": base = value * 4.44822
            elif unit == "kgf": base = value * 9.80665
            c1, c2 = st.columns(2)
            c1.metric("N",   f"{base:.4f}")
            c2.metric("kN",  f"{base/1000:.4f}")
            c1.metric("lbf", f"{base/4.44822:.4f}")
            c2.metric("kgf", f"{base/9.80665:.4f}")

        elif category == "Length":
            if unit == "mm":    base = value
            elif unit == "cm":  base = value * 10
            elif unit == "m":   base = value * 1000
            elif unit == "inch":base = value * 25.4
            elif unit == "ft":  base = value * 304.8
            c1, c2, c3 = st.columns(3)
            c1.metric("mm",   f"{base:.4f}")
            c2.metric("cm",   f"{base/10:.4f}")
            c3.metric("m",    f"{base/1000:.4f}")
            c1.metric("inch", f"{base/25.4:.4f}")
            c2.metric("ft",   f"{base/304.8:.4f}")

        elif category == "Temperature":
            if unit == "Celsius":      C = value
            elif unit == "Fahrenheit": C = (value - 32) * 5/9
            elif unit == "Kelvin":     C = value - 273.15
            c1, c2, c3 = st.columns(3)
            c1.metric("Celsius",    f"{C:.4f}")
            c2.metric("Fahrenheit", f"{(C * 9/5) + 32:.4f}")
            c3.metric("Kelvin",     f"{C + 273.15:.4f}")

        elif category == "Stress":
            if unit == "Pa":    base = value
            elif unit == "MPa": base = value * 1e6
            elif unit == "kPa": base = value * 1e3
            elif unit == "psi": base = value * 6894.76
            c1, c2 = st.columns(2)
            c1.metric("Pa",  f"{base:.4f}")
            c2.metric("kPa", f"{base/1e3:.4f}")
            c1.metric("MPa", f"{base/1e6:.4f}")
            c2.metric("psi", f"{base/6894.76:.4f}")

# ── TAB 2: Material Database ───────────────────────────────────────
with tab2:
    st.header("Material Property Database")
    st.caption("Search and filter 12 engineering materials across 6 key properties.")

    df = pd.read_csv("Materials.csv")

    col1, col2 = st.columns([1, 2])
    with col1:
        search = st.text_input("🔍 Search material", placeholder="e.g. Steel, Aluminium")
        min_yield = st.slider("Min Yield Strength (MPa)", 0, 1000, 0)
        min_density = st.slider("Min Density (kg/m³)", 0, 10000, 0)

    if search:
        df = df[df["Material"].str.contains(search, case=False)]
    df = df[df["Yield Strength (MPa)"] >= min_yield]
    df = df[df["Density (kg/m3)"] >= min_density]

    st.dataframe(df, use_container_width=True, height=400)
    st.caption(f"Showing {len(df)} of 12 materials")

    # Bar chart of Young's Modulus
    st.subheader("Young's Modulus Comparison")
    fig = go.Figure(go.Bar(
        x=df["Material"],
        y=df["Young's Modulus (GPa)"],
        marker_color="#e63946",
        text=df["Young's Modulus (GPa)"],
        textposition="outside"
    ))
    fig.update_layout(
        plot_bgcolor="#1c1f26",
        paper_bgcolor="#0e1117",
        font_color="white",
        xaxis_title="Material",
        yaxis_title="Young's Modulus (GPa)",
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

# ── TAB 3: Compare Materials ───────────────────────────────────────
with tab3:
    st.header("Compare Two Materials")
    st.caption("Select any two materials and compare their properties side by side.")

    df = pd.read_csv("Materials.csv")
    materials = df["Material"].tolist()

    col1, col2 = st.columns(2)
    with col1:
        mat1 = st.selectbox("Material 1", materials, index=0)
    with col2:
        mat2 = st.selectbox("Material 2", materials, index=1)

    m1 = df[df["Material"] == mat1].iloc[0]
    m2 = df[df["Material"] == mat2].iloc[0]

    properties = ["Density (kg/m3)", "Young's Modulus (GPa)", "Yield Strength (MPa)", "UTS (MPa)", "Thermal Conductivity (W/mK)", "Poisson's Ratio"]

    st.markdown("---")
    cols = st.columns(len(properties))
    for i, prop in enumerate(properties):
        short = prop.split("(")[0].strip()
        with cols[i]:
            st.metric(f"{short}", f"{m1[prop]}", delta=f"{round(m1[prop]-m2[prop], 3)} vs {mat2}")

    # Radar chart
    st.subheader("Visual Comparison")

    def normalize(df, properties):
        result = []
        for prop in properties:
            max_val = df[prop].max()
            result.append(round(m1[prop]/max_val, 3) if max_val != 0 else 0)
        return result

    norm1 = normalize(df, properties)
    norm2 = [round(m2[prop]/df[prop].max(), 3) if df[prop].max() != 0 else 0 for prop in properties]
    labels = [p.split("(")[0].strip() for p in properties]

    fig2 = go.Figure()
    fig2.add_trace(go.Scatterpolar(r=norm1 + [norm1[0]], theta=labels + [labels[0]], fill="toself", name=mat1, line_color="#e63946"))
    fig2.add_trace(go.Scatterpolar(r=norm2 + [norm2[0]], theta=labels + [labels[0]], fill="toself", name=mat2, line_color="#457b9d"))
    fig2.update_layout(
        polar=dict(bgcolor="#1c1f26", radialaxis=dict(visible=True, range=[0, 1])),
        paper_bgcolor="#0e1117",
        font_color="white",
        height=500,
        legend=dict(bgcolor="#1c1f26")
    )
    st.plotly_chart(fig2, use_container_width=True)
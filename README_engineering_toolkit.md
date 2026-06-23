# Engineering Toolkit ⚙️

**A web app for mechanical engineers** — convert units instantly, explore material properties, and compare materials visually with radar charts.

🔗 **Live Demo:** [engg-toolkit.streamlit.app](https://engg-toolkit.streamlit.app)

---

## Features

### ⚙️ Unit Converter
- 5 conversion categories: Pressure, Force, Length, Temperature, Stress
- Instant results across all units simultaneously
- Clean metric cards for easy reading

### 🔬 Material Property Database
- 12 engineering materials with 6 properties each
- Search by material name
- Filter by minimum yield strength and density
- Bar chart comparison of Young's Modulus across materials

### 📊 Material Comparison Mode
- Select any two materials and compare side by side
- Delta values show exact difference between materials
- Interactive radar chart for visual comparison across all 6 properties

---

## Materials Included

| Material | Density | Young's Modulus | Yield Strength |
|---|---|---|---|
| Structural Steel | 7850 kg/m³ | 200 GPa | 250 MPa |
| Stainless Steel | 8000 kg/m³ | 193 GPa | 215 MPa |
| Aluminium Alloy | 2700 kg/m³ | 69 GPa | 270 MPa |
| Titanium Alloy | 4430 kg/m³ | 114 GPa | 880 MPa |
| Carbon Fibre | 1600 kg/m³ | 70 GPa | 600 MPa |
| Copper | 8960 kg/m³ | 110 GPa | 70 MPa |
| Cast Iron | 7200 kg/m³ | 170 GPa | 250 MPa |
| + 5 more | — | — | — |

---

## Tech Stack

- **Python** — core logic and data processing
- **Streamlit** — web app framework
- **Pandas** — material database and filtering
- **Plotly** — interactive bar charts and radar charts

---

## Run Locally

```bash
# Clone the repo
git clone https://github.com/adiikashyy5/engineering-toolkit.git
cd engineering-toolkit

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

---

## Built by

**Aditya** — Mechanical Engineering student at Delhi Technological University (DTU), batch of 2028.  
Mech Co-Head of Team Raftaar DTU | Building at the intersection of engineering and AI.

🔗 [LinkedIn](https://www.linkedin.com/in/adiikashyy5) · [GitHub](https://github.com/adiikashyy5) · [LogicRead AI](https://logic-reading-app-final.vercel.app)

---

*If this helped you, drop a ⭐ on the repo.*

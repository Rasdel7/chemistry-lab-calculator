import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import re
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="Chemistry Lab Calculator",
    page_icon="🧪",
    layout="wide"
)

st.title("🧪 Chemistry Lab Calculator")
st.markdown("Molar mass, stoichiometry, pH, "
            "ideal gas law and periodic table.")
st.markdown("---")

# Periodic table data
ELEMENTS = {
    'H':  {'name': 'Hydrogen',   'mass': 1.008,   'num': 1,   'group': 1,  'period': 1, 'type': 'Nonmetal',        'boil': -252.9, 'melt': -259.1},
    'He': {'name': 'Helium',     'mass': 4.003,   'num': 2,   'group': 18, 'period': 1, 'type': 'Noble Gas',       'boil': -268.9, 'melt': -272.2},
    'Li': {'name': 'Lithium',    'mass': 6.941,   'num': 3,   'group': 1,  'period': 2, 'type': 'Alkali Metal',    'boil': 1342,   'melt': 180.5},
    'Be': {'name': 'Beryllium',  'mass': 9.012,   'num': 4,   'group': 2,  'period': 2, 'type': 'Alkaline Earth',  'boil': 2970,   'melt': 1287},
    'B':  {'name': 'Boron',      'mass': 10.811,  'num': 5,   'group': 13, 'period': 2, 'type': 'Metalloid',       'boil': 2550,   'melt': 2075},
    'C':  {'name': 'Carbon',     'mass': 12.011,  'num': 6,   'group': 14, 'period': 2, 'type': 'Nonmetal',        'boil': 3642,   'melt': 3550},
    'N':  {'name': 'Nitrogen',   'mass': 14.007,  'num': 7,   'group': 15, 'period': 2, 'type': 'Nonmetal',        'boil': -195.8, 'melt': -210.0},
    'O':  {'name': 'Oxygen',     'mass': 15.999,  'num': 8,   'group': 16, 'period': 2, 'type': 'Nonmetal',        'boil': -183.0, 'melt': -218.8},
    'F':  {'name': 'Fluorine',   'mass': 18.998,  'num': 9,   'group': 17, 'period': 2, 'type': 'Halogen',         'boil': -188.1, 'melt': -219.6},
    'Ne': {'name': 'Neon',       'mass': 20.180,  'num': 10,  'group': 18, 'period': 2, 'type': 'Noble Gas',       'boil': -246.1, 'melt': -248.6},
    'Na': {'name': 'Sodium',     'mass': 22.990,  'num': 11,  'group': 1,  'period': 3, 'type': 'Alkali Metal',    'boil': 883,    'melt': 97.8},
    'Mg': {'name': 'Magnesium',  'mass': 24.305,  'num': 12,  'group': 2,  'period': 3, 'type': 'Alkaline Earth',  'boil': 1090,   'melt': 650},
    'Al': {'name': 'Aluminium',  'mass': 26.982,  'num': 13,  'group': 13, 'period': 3, 'type': 'Post-transition', 'boil': 2519,   'melt': 660},
    'Si': {'name': 'Silicon',    'mass': 28.086,  'num': 14,  'group': 14, 'period': 3, 'type': 'Metalloid',       'boil': 3265,   'melt': 1414},
    'P':  {'name': 'Phosphorus', 'mass': 30.974,  'num': 15,  'group': 15, 'period': 3, 'type': 'Nonmetal',        'boil': 280.5,  'melt': 44.2},
    'S':  {'name': 'Sulfur',     'mass': 32.065,  'num': 16,  'group': 16, 'period': 3, 'type': 'Nonmetal',        'boil': 444.6,  'melt': 119.6},
    'Cl': {'name': 'Chlorine',   'mass': 35.453,  'num': 17,  'group': 17, 'period': 3, 'type': 'Halogen',         'boil': -34.0,  'melt': -101.5},
    'Ar': {'name': 'Argon',      'mass': 39.948,  'num': 18,  'group': 18, 'period': 3, 'type': 'Noble Gas',       'boil': -185.8, 'melt': -189.3},
    'K':  {'name': 'Potassium',  'mass': 39.098,  'num': 19,  'group': 1,  'period': 4, 'type': 'Alkali Metal',    'boil': 759,    'melt': 63.4},
    'Ca': {'name': 'Calcium',    'mass': 40.078,  'num': 20,  'group': 2,  'period': 4, 'type': 'Alkaline Earth',  'boil': 1484,   'melt': 842},
    'Fe': {'name': 'Iron',       'mass': 55.845,  'num': 26,  'group': 8,  'period': 4, 'type': 'Transition',      'boil': 2861,   'melt': 1538},
    'Cu': {'name': 'Copper',     'mass': 63.546,  'num': 29,  'group': 11, 'period': 4, 'type': 'Transition',      'boil': 2562,   'melt': 1085},
    'Zn': {'name': 'Zinc',       'mass': 65.38,   'num': 30,  'group': 12, 'period': 4, 'type': 'Transition',      'boil': 907,    'melt': 419.5},
    'Br': {'name': 'Bromine',    'mass': 79.904,  'num': 35,  'group': 17, 'period': 4, 'type': 'Halogen',         'boil': 59.0,   'melt': -7.2},
    'Kr': {'name': 'Krypton',    'mass': 83.798,  'num': 36,  'group': 18, 'period': 4, 'type': 'Noble Gas',       'boil': -153.2, 'melt': -157.4},
    'Ag': {'name': 'Silver',     'mass': 107.868, 'num': 47,  'group': 11, 'period': 5, 'type': 'Transition',      'boil': 2162,   'melt': 961.8},
    'I':  {'name': 'Iodine',     'mass': 126.904, 'num': 53,  'group': 17, 'period': 5, 'type': 'Halogen',         'boil': 184.3,  'melt': 113.7},
    'Au': {'name': 'Gold',       'mass': 196.967, 'num': 79,  'group': 11, 'period': 6, 'type': 'Transition',      'boil': 2856,   'melt': 1064},
    'Hg': {'name': 'Mercury',    'mass': 200.592, 'num': 80,  'group': 12, 'period': 6, 'type': 'Transition',      'boil': 356.7,  'melt': -38.8},
    'Pb': {'name': 'Lead',       'mass': 207.2,   'num': 82,  'group': 14, 'period': 6, 'type': 'Post-transition', 'boil': 1749,   'melt': 327.5},
    'U':  {'name': 'Uranium',    'mass': 238.029, 'num': 92,  'group': 3,  'period': 7, 'type': 'Actinide',        'boil': 4131,   'melt': 1135},
}

TYPE_COLORS = {
    'Nonmetal':        '#3498db',
    'Noble Gas':       '#9b59b6',
    'Alkali Metal':    '#e74c3c',
    'Alkaline Earth':  '#e67e22',
    'Metalloid':       '#2ecc71',
    'Halogen':         '#1abc9c',
    'Transition':      '#f39c12',
    'Post-transition': '#95a5a6',
    'Actinide':        '#c0392b',
}

def parse_formula(formula):
    """Parse chemical formula → {element: count}"""
    pattern = r'([A-Z][a-z]?)(\d*)'
    matches = re.findall(pattern, formula)
    composition = {}
    for elem, count in matches:
        if elem in ELEMENTS:
            composition[elem] = \
                composition.get(elem, 0) + \
                int(count) if count else \
                composition.get(elem, 0) + 1
    return composition

def molar_mass(formula):
    composition = parse_formula(formula)
    if not composition:
        return 0, {}
    total = sum(
        ELEMENTS[e]['mass'] * n
        for e, n in composition.items()
        if e in ELEMENTS
    )
    return round(total, 3), composition

def ph_from_concentration(conc, acid=True):
    if conc <= 0:
        return None
    if acid:
        return round(-np.log10(conc), 2)
    else:
        poh = round(-np.log10(conc), 2)
        return round(14 - poh, 2)

def ideal_gas(P=None, V=None,
               n=None, T=None):
    R = 0.08206  # L·atm/mol·K
    if P is None and V and n and T:
        return round(n * R * T / V, 4)
    if V is None and P and n and T:
        return round(n * R * T / P, 4)
    if n is None and P and V and T:
        return round(P * V / (R * T), 4)
    if T is None and P and V and n:
        return round(P * V / (n * R), 4)
    return None

# Tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "⚖️ Molar Mass",
    "🔬 Stoichiometry",
    "💧 pH Calculator",
    "💨 Ideal Gas Law",
    "🔭 Periodic Table",
    "🧮 Unit Converter"
])

# Tab 1 — Molar Mass
with tab1:
    st.markdown("### ⚖️ Molar Mass Calculator")

    col1, col2 = st.columns([1, 1])

    with col1:
        formula_input = st.text_input(
            "Enter chemical formula:",
            value="H2O",
            placeholder="e.g. NaCl, H2SO4, C6H12O6"
        )

        common_compounds = {
            "Water":              "H2O",
            "Sodium Chloride":    "NaCl",
            "Glucose":            "C6H12O6",
            "Sulfuric Acid":      "H2SO4",
            "Carbon Dioxide":     "CO2",
            "Ammonia":            "NH3",
            "Ethanol":            "C2H5OH",
            "Calcium Carbonate":  "CaCO3",
            "Sodium Hydroxide":   "NaOH",
            "Iron Oxide":         "Fe2O3"
        }
        quick = st.selectbox(
            "Or pick a common compound:",
            ["Custom"] + list(
                common_compounds.keys()))
        if quick != "Custom":
            formula_input = common_compounds[quick]

        if formula_input:
            mass, composition = molar_mass(
                formula_input)

            if mass > 0:
                st.success(
                    f"**{formula_input}** — "
                    f"Molar Mass: **{mass} g/mol**")

                grams = st.number_input(
                    "Calculate moles from grams:",
                    min_value=0.0, value=18.0,
                    step=0.1)
                if grams > 0:
                    moles = round(grams / mass, 4)
                    molecules = round(
                        moles * 6.022e23, 3)
                    st.info(
                        f"**{grams}g** of "
                        f"{formula_input} = "
                        f"**{moles} mol** = "
                        f"**{molecules:.3e} molecules**")
            else:
                st.error(
                    "Could not parse formula. "
                    "Check element symbols.")

    with col2:
        if formula_input and \
                molar_mass(formula_input)[0] > 0:
            mass, composition = molar_mass(
                formula_input)

            # Element breakdown
            st.markdown("#### 📊 Element Breakdown")
            breakdown = []
            for elem, count in composition.items():
                if elem in ELEMENTS:
                    elem_mass = \
                        ELEMENTS[elem]['mass'] * count
                    breakdown.append({
                        'Element': elem,
                        'Name': ELEMENTS[elem]['name'],
                        'Count': count,
                        'Mass (g/mol)': round(
                            elem_mass, 3),
                        'Mass %': round(
                            elem_mass / mass * 100, 1)
                    })

            bd_df = pd.DataFrame(breakdown)
            st.dataframe(bd_df,
                         use_container_width=True,
                         hide_index=True)

            # Pie chart
            fig = px.pie(
                bd_df,
                values='Mass %',
                names='Element',
                title=f'Mass Composition of '
                      f'{formula_input}',
                color_discrete_sequence=
                    px.colors.qualitative.Set2
            )
            fig.update_layout(height=300)
            st.plotly_chart(fig,
                            use_container_width=True)

# Tab 2 — Stoichiometry
with tab2:
    st.markdown("### 🔬 Stoichiometry Calculator")
    st.markdown("Calculate reactant/product "
                "amounts from a balanced equation.")

    st.info("""
    **How to use:**
    Enter a balanced equation like:
    `2H2 + O2 → 2H2O`
    Then enter grams of a known reactant
    to find how much product is formed.
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### ⚗️ Common Reactions")
        reactions = {
            "Water formation":
                ("2H2", "O2", "2H2O", 2, 1, 2),
            "Iron rusting":
                ("4Fe", "3O2", "2Fe2O3", 4, 3, 2),
            "Combustion of methane":
                ("CH4", "2O2", "CO2 + 2H2O", 1, 2, 1),
            "Neutralization (HCl + NaOH)":
                ("HCl", "NaOH", "NaCl + H2O", 1, 1, 1),
        }
        rxn_name = st.selectbox(
            "Select reaction:",
            list(reactions.keys()))
        rxn = reactions[rxn_name]
        reactant1, reactant2, product, \
            coeff1, coeff2, coeff_prod = rxn

        st.markdown(
            f"**Equation:** "
            f"{coeff1} {reactant1} + "
            f"{coeff2} {reactant2} → "
            f"{coeff_prod} {product}")

        mass1, comp1 = molar_mass(
            reactant1.replace(str(coeff1), ''))
        mass_prod, _ = molar_mass(
            product.split('+')[0].strip()
            .replace('2', '', 1)
            if 'CO2' not in product
            else 'CO2')

        grams_reactant = st.number_input(
            f"Grams of {reactant1}:",
            min_value=0.1, value=10.0, step=0.1)

        if st.button("⚗️ Calculate",
                     type="primary"):
            if mass1 > 0 and mass_prod > 0:
                moles_r = grams_reactant / mass1
                moles_p = moles_r * \
                    (coeff_prod / coeff1)
                grams_p = moles_p * mass_prod

                st.success(f"""
                **Results:**
                - Moles of {reactant1}: **{moles_r:.4f} mol**
                - Moles of {product}: **{moles_p:.4f} mol**
                - Grams of {product} produced: **{grams_p:.3f} g**
                """)

    with col2:
        st.markdown("#### 📐 Limiting Reagent")
        st.markdown("Find which reactant runs out first.")

        r1_name = st.text_input(
            "Reactant 1 formula:", value="H2")
        r1_grams = st.number_input(
            "Grams of Reactant 1:", 0.1, 1000.0, 4.0)
        r1_coeff = st.number_input(
            "Coefficient of R1:", 1, 10, 2)

        r2_name = st.text_input(
            "Reactant 2 formula:", value="O2")
        r2_grams = st.number_input(
            "Grams of Reactant 2:", 0.1, 1000.0, 32.0)
        r2_coeff = st.number_input(
            "Coefficient of R2:", 1, 10, 1)

        if st.button("🔍 Find Limiting Reagent"):
            m1, _ = molar_mass(r1_name)
            m2, _ = molar_mass(r2_name)
            if m1 > 0 and m2 > 0:
                moles1 = r1_grams / m1
                moles2 = r2_grams / m2
                ratio1 = moles1 / r1_coeff
                ratio2 = moles2 / r2_coeff

                if ratio1 < ratio2:
                    limiting  = r1_name
                    excess    = r2_name
                else:
                    limiting  = r2_name
                    excess    = r1_name

                st.error(
                    f"⚠️ **Limiting Reagent:** "
                    f"{limiting}")
                st.success(
                    f"✅ **Excess Reagent:** {excess}")
                st.info(
                    f"Mole ratio R1: {ratio1:.4f} | "
                    f"R2: {ratio2:.4f}")

# Tab 3 — pH Calculator
with tab3:
    st.markdown("### 💧 pH Calculator")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Calculate pH")
        solution_type = st.radio(
            "Solution type:",
            ["Acid (H⁺ concentration)",
             "Base (OH⁻ concentration)",
             "Enter pH directly"])

        if "directly" not in solution_type:
            conc = st.number_input(
                "Concentration (mol/L):",
                min_value=1e-14,
                max_value=10.0,
                value=0.01,
                format="%.6f"
            )
            is_acid = "Acid" in solution_type
            ph = ph_from_concentration(
                conc, is_acid)
        else:
            ph = st.slider(
                "pH value:", 0.0, 14.0, 7.0, 0.1)

        if ph is not None:
            poh = round(14 - ph, 2)
            h_conc  = round(10**(-ph), 8)
            oh_conc = round(10**(-poh), 8)

            if ph < 7:
                label = "Acidic 🔴"
                color = "#e74c3c"
            elif ph > 7:
                label = "Basic/Alkaline 🔵"
                color = "#3498db"
            else:
                label = "Neutral ⚪"
                color = "#95a5a6"

            st.markdown(
                f"<h2 style='color:{color}'>"
                f"pH = {ph} — {label}</h2>",
                unsafe_allow_html=True)

            c1, c2, c3, c4 = st.columns(4)
            c1.metric("pH",  ph)
            c2.metric("pOH", poh)
            c3.metric("[H⁺]", f"{h_conc:.2e}")
            c4.metric("[OH⁻]", f"{oh_conc:.2e}")

    with col2:
        # pH scale visualization
        st.markdown("#### 🎨 pH Scale")
        ph_values = list(range(15))
        colors_ph = [
            '#FF0000', '#FF3300', '#FF6600',
            '#FF9900', '#FFCC00', '#CCFF00',
            '#99FF00', '#00FF00', '#00FF66',
            '#00FFCC', '#00CCFF', '#0099FF',
            '#0066FF', '#0033FF', '#0000FF'
        ]
        labels_ph = [
            'Battery Acid', 'Stomach Acid',
            'Lemon Juice', 'Vinegar',
            'Coffee', 'Rain Water',
            'Milk', 'Pure Water',
            'Baking Soda', 'Toothpaste',
            'Milk of Magnesia', 'Ammonia',
            'Bleach', 'Oven Cleaner', 'Drain Cleaner'
        ]

        fig_ph = go.Figure()
        for i, (val, col, label) in enumerate(
            zip(ph_values, colors_ph, labels_ph)
        ):
            fig_ph.add_trace(go.Bar(
                x=[1], y=[val],
                name=f"pH {val}",
                marker_color=col,
                showlegend=False,
                hovertemplate=
                    f"pH {val}: {label}<extra></extra>"
            ))

        if ph is not None:
            fig_ph.add_hline(
                y=ph,
                line_color="white",
                line_width=3,
                annotation_text=f" ← Your solution (pH {ph})",
                annotation_font_color="white"
            )

        fig_ph.update_layout(
            title='pH Scale (0-14)',
            barmode='stack',
            height=400,
            template='plotly_dark',
            xaxis_visible=False,
            yaxis_title='pH Value'
        )
        st.plotly_chart(fig_ph,
                        use_container_width=True)

        # Common substances pH
        st.markdown("#### 📋 Common Substance pH")
        substances = pd.DataFrame({
            'Substance':    labels_ph,
            'pH':           ph_values,
            'Type':         ['Acid']*7 +
                            ['Neutral'] +
                            ['Base']*6
        })
        st.dataframe(
            substances,
            use_container_width=True,
            hide_index=True)

# Tab 4 — Ideal Gas Law
with tab4:
    st.markdown("### 💨 Ideal Gas Law — PV = nRT")
    st.markdown("Solve for any variable given the others.")

    st.latex(r'PV = nRT \quad R = 0.08206 \frac{L \cdot atm}{mol \cdot K}')

    col1, col2 = st.columns(2)

    with col1:
        solve_for = st.selectbox(
            "Solve for:",
            ["Pressure (P)", "Volume (V)",
             "Moles (n)", "Temperature (T)"])

        if "Pressure" not in solve_for:
            P = st.number_input(
                "Pressure (atm):", 0.01, 1000.0, 1.0)
        else:
            P = None

        if "Volume" not in solve_for:
            V = st.number_input(
                "Volume (L):", 0.01, 10000.0, 22.4)
        else:
            V = None

        if "Moles" not in solve_for:
            n = st.number_input(
                "Moles (mol):", 0.001, 1000.0, 1.0)
        else:
            n = None

        if "Temperature" not in solve_for:
            T_C = st.number_input(
                "Temperature (°C):",
                -273.0, 5000.0, 0.0)
            T = T_C + 273.15
        else:
            T = None

        if st.button("🔢 Calculate",
                     type="primary"):
            result = ideal_gas(P, V, n, T)
            if result:
                unit_map = {
                    "Pressure (P)":    ("atm", "P"),
                    "Volume (V)":      ("L", "V"),
                    "Moles (n)":       ("mol", "n"),
                    "Temperature (T)": ("K", "T")
                }
                unit, var = unit_map[solve_for]
                st.success(
                    f"**{var} = {result} {unit}**")

                if "Temperature" in solve_for:
                    T_celsius = round(result - 273.15, 2)
                    st.info(
                        f"Temperature = "
                        f"{T_celsius} °C")
            else:
                st.error("Check your inputs!")

    with col2:
        st.markdown("#### 📊 P-V Relationship")
        st.markdown(
            "Boyle's Law: P ∝ 1/V at constant n, T")

        n_boyle = st.slider("Moles:", 0.1, 5.0, 1.0)
        T_boyle = st.slider(
            "Temperature (K):", 200, 1000, 300)

        volumes = np.linspace(1, 50, 100)
        R       = 0.08206
        pressures = n_boyle * R * T_boyle / volumes

        fig_gas = go.Figure()
        fig_gas.add_trace(go.Scatter(
            x=volumes, y=pressures,
            mode='lines',
            line=dict(color='#3498db', width=2),
            fill='tozeroy',
            fillcolor='rgba(52,152,219,0.1)',
            name='Pressure'
        ))
        fig_gas.update_layout(
            title="Pressure vs Volume (Boyle's Law)",
            xaxis_title='Volume (L)',
            yaxis_title='Pressure (atm)',
            height=350,
            template='plotly_white'
        )
        st.plotly_chart(fig_gas,
                        use_container_width=True)

        # Standard conditions
        st.markdown("#### 📌 Reference Values")
        ref = pd.DataFrame({
            'Condition': ['STP', 'NTP', 'SATP'],
            'Temperature': ['0°C (273.15 K)',
                            '20°C (293.15 K)',
                            '25°C (298.15 K)'],
            'Pressure': ['1 atm', '1 atm', '1 bar'],
            'Molar Vol': ['22.4 L', '24.0 L', '24.8 L']
        })
        st.dataframe(ref,
                     use_container_width=True,
                     hide_index=True)

# Tab 5 — Periodic Table
with tab5:
    st.markdown("### 🔭 Periodic Table Explorer")

    col1, col2 = st.columns([1, 2])

    with col1:
        search_elem = st.selectbox(
            "Select element:",
            list(ELEMENTS.keys()),
            format_func=lambda x:
                f"{x} — {ELEMENTS[x]['name']}")

        elem = ELEMENTS[search_elem]

        st.markdown(
            f"<div style='background:"
            f"{TYPE_COLORS.get(elem['type'], '#555')};"
            f"padding:20px;border-radius:12px;"
            f"text-align:center;color:white'>"
            f"<h1 style='margin:0'>{search_elem}</h1>"
            f"<p style='margin:4px 0'>"
            f"{elem['name']}</p>"
            f"<p style='margin:0;opacity:0.8'>"
            f"#{elem['num']}</p>"
            f"</div>",
            unsafe_allow_html=True)

        st.markdown("---")
        st.markdown(f"**Atomic Number:** {elem['num']}")
        st.markdown(f"**Atomic Mass:** {elem['mass']} u")
        st.markdown(f"**Group:** {elem['group']}")
        st.markdown(f"**Period:** {elem['period']}")
        st.markdown(f"**Type:** {elem['type']}")
        st.markdown(
            f"**Melting Point:** {elem['melt']} °C")
        st.markdown(
            f"**Boiling Point:** {elem['boil']} °C")

    with col2:
        # Element type distribution
        type_counts = pd.Series(
            [e['type'] for e in ELEMENTS.values()]
        ).value_counts()
        fig_types = px.pie(
            values=type_counts.values,
            names=type_counts.index,
            title='Elements by Type',
            color=type_counts.index,
            color_discrete_map=TYPE_COLORS
        )
        fig_types.update_layout(height=300)
        st.plotly_chart(fig_types,
                        use_container_width=True)

        # Mass vs atomic number
        elem_df = pd.DataFrame([
            {
                'Symbol': sym,
                'Name':   data['name'],
                'Number': data['num'],
                'Mass':   data['mass'],
                'Type':   data['type'],
                'Period': data['period']
            }
            for sym, data in ELEMENTS.items()
        ]).sort_values('Number')

        fig_mass = px.scatter(
            elem_df,
            x='Number', y='Mass',
            color='Type',
            text='Symbol',
            title='Atomic Mass vs Atomic Number',
            color_discrete_map=TYPE_COLORS,
            hover_data=['Name']
        )
        fig_mass.update_traces(
            textposition='top center',
            textfont_size=9)
        fig_mass.update_layout(
            height=350, template='plotly_white')
        st.plotly_chart(fig_mass,
                        use_container_width=True)

# Tab 6 — Unit Converter
with tab6:
    st.markdown("### 🧮 Chemistry Unit Converter")

    conversion_type = st.selectbox(
        "What to convert:",
        ["Temperature", "Pressure",
         "Energy", "Concentration"])

    col1, col2 = st.columns(2)

    if conversion_type == "Temperature":
        with col1:
            temp_in  = st.number_input(
                "Value:", value=100.0)
            temp_from = st.selectbox(
                "From:", ["Celsius", "Fahrenheit",
                           "Kelvin"])
        with col2:
            temp_to = st.selectbox(
                "To:", ["Kelvin", "Celsius",
                         "Fahrenheit"])
            # Convert to Celsius first
            if temp_from == "Fahrenheit":
                c = (temp_in - 32) * 5/9
            elif temp_from == "Kelvin":
                c = temp_in - 273.15
            else:
                c = temp_in
            # Then to target
            if temp_to == "Fahrenheit":
                result = round(c * 9/5 + 32, 3)
            elif temp_to == "Kelvin":
                result = round(c + 273.15, 3)
            else:
                result = round(c, 3)
            st.metric(
                f"{temp_from} → {temp_to}",
                f"{result}")

    elif conversion_type == "Pressure":
        with col1:
            pres_in   = st.number_input(
                "Value:", value=1.0)
            pres_from = st.selectbox(
                "From:", ["atm", "Pa", "kPa",
                           "mmHg", "bar", "psi"])
        with col2:
            pres_to = st.selectbox(
                "To:", ["Pa", "kPa", "atm",
                         "mmHg", "bar", "psi"])
            to_pa = {
                "atm": 101325, "Pa": 1,
                "kPa": 1000, "mmHg": 133.322,
                "bar": 100000, "psi": 6894.76
            }
            pa_val = pres_in * to_pa[pres_from]
            result = round(
                pa_val / to_pa[pres_to], 6)
            st.metric(
                f"{pres_from} → {pres_to}",
                f"{result}")

    elif conversion_type == "Energy":
        with col1:
            en_in   = st.number_input(
                "Value:", value=1.0)
            en_from = st.selectbox(
                "From:", ["Joules", "kJ",
                           "kcal", "eV", "cal"])
        with col2:
            en_to = st.selectbox(
                "To:", ["kJ", "Joules",
                         "kcal", "eV", "cal"])
            to_j = {
                "Joules": 1, "kJ": 1000,
                "kcal": 4184, "eV": 1.602e-19,
                "cal": 4.184
            }
            j_val  = en_in * to_j[en_from]
            result = round(j_val / to_j[en_to], 8)
            st.metric(
                f"{en_from} → {en_to}",
                f"{result}")

    else:  # Concentration
        with col1:
            conc_in  = st.number_input(
                "Molarity (M):", value=1.0)
            mw       = st.number_input(
                "Molar Mass (g/mol):", value=58.44)
            vol_l    = st.number_input(
                "Volume (L):", value=1.0)
        with col2:
            grams_needed = round(
                conc_in * mw * vol_l, 3)
            mmol         = round(
                conc_in * vol_l * 1000, 3)
            st.metric("Grams needed",
                      f"{grams_needed} g")
            st.metric("Millimoles",
                      f"{mmol} mmol")
            st.info(
                f"To make {conc_in}M solution: "
                f"dissolve **{grams_needed}g** "
                f"in {vol_l}L solvent")

st.markdown("---")
st.markdown(
    "Built by **Jyotiraditya** | "
    "Chemistry Lab Calculator | "
    "Molar mass · pH · Gas Law · Periodic Table"
)
import streamlit as st
import sympy as sp
import matplotlib.pyplot as plt
import numpy as np

# Setup
st.set_page_config(page_title="Abi-Mathe Trainer", page_icon="📘")
st.title("📘 Abi-Mathe Trainer")
st.caption("Ableiten · Aufleiten · Umformen · Verstehen")

x = sp.symbols('x')

# =========================
# FUNKTIONSBAUKASTEN
# =========================
st.header("1️⃣ Funktionsbaukasten")

col1, col2, col3 = st.columns(3)

with col1:
    a = st.number_input("a (Vorfaktor)", value=1)
    n = st.number_input("n (Potenz)", value=2)

with col2:
    mit_exp = st.checkbox("e-Funktion (e^x)")
    mit_produkt = st.checkbox("Produkt mit x")

with col3:
    b = st.number_input("b (Konstante)", value=0)

# Funktion bauen
funktion = a * x**n + b

if mit_exp:
    funktion = funktion * sp.exp(x)

if mit_produkt:
    funktion = funktion * x

st.subheader("Deine Funktion:")
st.latex("f(x) = " + sp.latex(funktion))

# =========================
# RECHNER
# =========================
st.header("2️⃣ Rechner")

aktion = st.radio(
    "Was möchtest du berechnen?",
    ["Ableitung", "Stammfunktion", "Bestimmtes Integral", "Tangente"]
)

if aktion == "Ableitung":
    ableitung = sp.diff(funktion, x)
    st.latex("f'(x) = " + sp.latex(ableitung))

elif aktion == "Stammfunktion":
    stamm = sp.integrate(funktion, x)
    st.latex("F(x) = " + sp.latex(stamm))

elif aktion == "Bestimmtes Integral":
    a_int = st.number_input("Untere Grenze", value=0.0)
    b_int = st.number_input("Obere Grenze", value=1.0)
    integral = sp.integrate(funktion, (x, a_int, b_int))
    st.latex(r"\int_{" + str(a_int) + "}^{" + str(b_int) + "} f(x)\,dx = " + sp.latex(integral))

elif aktion == "Tangente":
    x0 = st.number_input("Tangentenstelle x₀", value=1.0)
    m = sp.diff(funktion, x).subs(x, x0)
    y0 = funktion.subs(x, x0)
    tangente = m * (x - x0) + y0
    st.latex("t(x) = " + sp.latex(tangente))

# =========================
# ABI-TRAINER
# =========================
st.header("3️⃣ Abi-Trainer (Lehrer-Modus)")

trainer = st.selectbox(
    "Was willst du verstehen?",
    [
        "Produktregel",
        "Kettenregel",
        "Umstellen nach x",
        "Typische Abi-Fehler"
    ]
)

if trainer == "Produktregel":
    st.markdown("""
**Produktregel:**

Wenn  
f(x) = u(x) · v(x)

dann gilt:  
f'(x) = u'(x) · v(x) + u(x) · v'(x)

👉 **Beide Funktionen bleiben erhalten, aber immer eine wird abgeleitet**
""")

elif trainer == "Kettenregel":
    st.markdown("""
**Kettenregel:**

Wenn  
f(x) = g(h(x))

dann gilt:  
f'(x) = g'(h(x)) · h'(x)

👉 **Äußere Funktion ableiten, innere stehen lassen, dann mal innere Ableitung**
""")

elif trainer == "Umstellen nach x":
    st.markdown("""
**Typisches Abi-Problem:**  
x + 1 = e^x

❌ Man kann x **nicht** elementar isolieren  
✅ Lösung über **Lambert-W-Funktion**

👉 Im Abi reicht oft:  
„Die Gleichung ist nicht algebraisch lösbar“
""")

elif trainer == "Typische Abi-Fehler":
    st.markdown("""
🚫 Häufige Fehler:
- e^x → x·e^(x-1) ❌
- Produktregel vergessen
- Stammfunktion ohne +C
- e^x falsch integriert

✅ Merke:  
Ableitung von e^x ist **immer e^x**
""")

# =========================
# GRAPH
# =========================
st.header("4️⃣ Graph")

f_lambd = sp.lambdify(x, funktion, "numpy")
x_vals = np.linspace(-5, 5, 400)
y_vals = f_lambd(x_vals)

fig, ax = plt.subplots()
ax.plot(x_vals, y_vals)
ax.axhline(0)
ax.axvline(0)
st.pyplot(fig)

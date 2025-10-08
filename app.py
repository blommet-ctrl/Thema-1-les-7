import streamlit as st

# --- Titel en intro ---
st.set_page_config(page_title="Geschiedenis-GPT 🛶", page_icon="🛡️", layout="centered")

st.title("🛶 Geschiedenis-GPT")
st.markdown("👋 Welkom! We gaan samen leren over **Vikingen**, tijdlijnen en historische bronnen.")
st.divider()

# --- Vragen en antwoorden ---
vragen = {
    "Wat is een drakar?": "Een drakar is een lang Viking-schip dat werd gebruikt voor handel en oorlog.",
    "Wanneer leefden de Vikingen?": "De Vikingen leefden ongeveer tussen 800 en 1100 na Christus.",
    "Wat is een historische bron?": "Een historische bron is iets uit het verleden dat ons informatie geeft, zoals een kaart, tekst of afbeelding.",
    "Wat betekent 'Normandische dreiging'?": "Dat betekent dat de Normandiërs (zoals Vikingen) dorpen en steden aanvielen in Europa."
}

# --- Vraagselectie ---
st.subheader("❓ Stel je vraag over de Vikingen:")
vraag = st.selectbox("Kies een vraag:", list(vragen.keys()) + ["(Andere vraag)"])

# --- Antwoord tonen ---
if vraag in vragen:
    st.success("💡 " + vragen[vraag])
else:
    st.warning("Sorry, dat weet ik nog niet. Probeer een andere vraag.")

# --- Afsluitbericht ---
st.divider()
st.markdown("📘 **Tot de volgende keer!** 👋")

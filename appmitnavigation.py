import streamlit as st

# --- APP KONFIG ---
st.set_page_config(
    page_title="Meine Streamlit App",
    page_icon="✨",
    layout="centered"
)

# --- SIDEBAR ---
st.sidebar.title("📚 Navigation")
page = st.sidebar.radio("Seite auswählen", ["🏠 Home", "📝 Personal Fragebogen", "👤 Über dich"])

st.sidebar.markdown("---")
st.sidebar.info("Eine moderne Streamlit App – gebaut mit ❤️ und Python.")

# --- HOME ---
if page == "🏠 Home":
    st.title("✨ Willkommen in deiner Streamlit App")
    st.write("Dies ist eine moderne Beispiel-App mit Navigation und einem schönen Design.")

    st.subheader("Was diese App bietet:")
    st.markdown("""
    - 📝 Ein vollständiges Personal‑Formular  
    - 🎨 Modernes Layout  
    - 📚 Mehrere Seiten  
    - ⚡ Einfach erweiterbar  
    """)

    st.success("Wähle links eine Seite aus, um loszulegen.")

# --- PERSONAL FRAGEBOGEN ---
elif page == "📝 Personal Fragebogen":
    st.title("📝 Personal Fragebogen")
    st.write("Bitte fülle das Formular sorgfältig aus.")

    with st.form("personal_form"):
        st.header("👤 Persönliche Daten")
        col1, col2 = st.columns(2)
        with col1:
            vorname = st.text_input("Vorname")
            geburtsdatum = st.date_input("Geburtsdatum")
            telefon = st.text_input("Telefonnummer")
        with col2:
            nachname = st.text_input("Nachname")
            geschlecht = st.selectbox("Geschlecht", ["Männlich", "Weiblich", "Divers"])
            email = st.text_input("E-Mail-Adresse")

        st.header("🏠 Adresse")
        strasse = st.text_input("Straße und Hausnummer")
        plz = st.text_input("PLZ")
        ort = st.text_input("Ort")
        land = st.text_input("Land", "Deutschland")

        st.header("🎓 Ausbildung & Beruf")
        schulabschluss = st.selectbox(
            "Höchster Schulabschluss",
            ["Kein Abschluss", "Hauptschule", "Realschule", "Abitur", "Bachelor", "Master", "Promotion"]
        )
        beruf = st.text_input("Aktueller Beruf")
        erfahrung = st.slider("Berufserfahrung (Jahre)", 0, 40, 1)

        st.header("💬 Persönliche Einschätzung")
        motivation = st.text_area("Was motiviert dich beruflich?")
        staerken = st.text_area("Was sind deine Stärken?")
        schwächen = st.text_area("Welche Bereiche möchtest du verbessern?")

        zustimmung = st.checkbox("Ich bestätige, dass meine Angaben korrekt sind.")

        submitted = st.form_submit_button("Absenden")

    if submitted:
        if not zustimmung:
            st.error("Bitte bestätige die Datenverarbeitung.")
        else:
            st.success("Danke! Dein Fragebogen wurde gespeichert.")
            st.json({
                "Vorname": vorname,
                "Nachname": nachname,
                "Geburtsdatum": str(geburtsdatum),
                "Geschlecht": geschlecht,
                "Telefon": telefon,
                "E-Mail": email,
                "Adresse": f"{strasse}, {plz} {ort}, {land}",
                "Schulabschluss": schulabschluss,
                "Beruf": beruf,
                "Erfahrung": erfahrung,
                "Motivation": motivation,
                "Stärken": staerken,
                "Schwächen": schwächen
            })

# --- ÜBER DICH ---
elif page == "👤 Über dich":
    st.title("👤 Über dich")
    st.write("Eine kleine Seite, um dich besser kennenzulernen.")

    name = st.text_input("Wie heißt du?")
    hobby = st.text_input("Was ist dein Hobby?")
    stimmung = st.slider("Wie geht es dir heute?", 0, 10, 7)

    if st.button("Speichern"):
        st.success("Danke für deine Angaben!")
        st.write(f"**Name:** {name}")
        st.write(f"**Hobby:** {hobby}")
        st.write(f"**Stimmung:** {stimmung}/10")

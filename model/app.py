import joblib
import streamlit as st

Model = joblib. load(r"models/model_logistic_regression.pkl")
Model = joblib. load(r"models/tfidf_vectorizer.pkl")

st. title("Aplikasi klasifikasi komentar publik")
st.write("Aplikasi ini digunakan untuk mengklasifikasikan komentar publik ke dalam kategori positif atau negatif menggunakan teknologi NLP dengan memanfaatkan model meachine learning Logistic Regression.")
st.txt_input("Masukkan komentar publik Anda di sini:")
st.button("Submit")
f st.button("Submit"):
    if input.strip() == "":
        st.warning("Silakan masukkan komentar publik terlebih dahulu.")
    else:
        vector = tfidf.transform([input])
        prediksi = model.predict(vektor)[0]

        lael_map = {
            0: "Negatif",
            1: "Positif"
        }
        st.subheader("Hasil Analisis Komentar")
        st.write("*Komentar Publik:*", label_map.
        get(prediksi, prediksi))
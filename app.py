import sys
from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from data_loader import load_data
from clustering import fit_kmeans, evaluate_k, make_profile

st.set_page_config(page_title="Student Insights", page_icon="🎓", layout="wide")
st.title("🎓 Student Insights")
st.caption("Analyse exploratoire et segmentation des profils étudiants avec K-Means")

uploaded = st.sidebar.file_uploader("Importer un CSV UCI compatible (séparateur ;)", type=["csv"])
k = st.sidebar.slider("Nombre de clusters (k)", min_value=2, max_value=6, value=3)

try:
    df = load_data(uploaded)
    clustered, model, scaler, x, x_scaled = fit_kmeans(df, k=k)
except Exception as exc:
    st.error(f"Impossible de charger ou traiter les données : {exc}")
    st.info("Vérifiez la connexion Internet ou importez student-mat.csv depuis l'UCI.")
    st.stop()

profile = make_profile(clustered)
evaluation = evaluate_k(x_scaled)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Étudiants", f"{len(df)}")
c2.metric("Variables utilisées", f"{len(x.columns)}")
c3.metric("Clusters", f"{k}")
c4.metric("Note moyenne G3", f"{df['G3'].mean():.2f}/20")

st.subheader("1. Répartition des clusters")
counts = clustered["Cluster"].value_counts().sort_index().rename_axis("Cluster").reset_index(name="Effectif")
fig = px.bar(counts, x="Cluster", y="Effectif", color="Cluster", text="Effectif",
             title="Nombre d'étudiants par cluster")
st.plotly_chart(fig, use_container_width=True)

st.subheader("2. Profil des groupes")
st.dataframe(profile, use_container_width=True, hide_index=True)
fig2 = px.box(clustered, x="Cluster", y="G3", color="Cluster",
              title="Distribution de la note finale G3 par cluster")
st.plotly_chart(fig2, use_container_width=True)

st.subheader("3. Habitudes d'étude et résultats")
fig3 = px.scatter(clustered, x="studytime", y="G3", color="Cluster",
                  size="absences", hover_data=["age", "failures", "G1", "G2"],
                  title="Temps d'étude et note finale (taille = absences)")
st.plotly_chart(fig3, use_container_width=True)

st.subheader("4. Évaluation du nombre de clusters")
if not evaluation.empty:
    left, right = st.columns(2)
    with left:
        st.plotly_chart(px.line(evaluation, x="k", y="inertia", markers=True,
                                title="Méthode du coude — inertie"), use_container_width=True)
    with right:
        st.plotly_chart(px.line(evaluation, x="k", y="silhouette", markers=True,
                                title="Score de silhouette"), use_container_width=True)
else:
    st.warning("Pas assez de lignes pour calculer les métriques.")

st.subheader("5. Explorer les données segmentées")
st.dataframe(clustered, use_container_width=True)
st.download_button("Télécharger les résultats CSV",
                   clustered.to_csv(index=False).encode("utf-8"),
                   file_name="student_clusters.csv", mime="text/csv")

st.info("Interprétation : les noms de profils sont indicatifs et calculés à partir de la moyenne G3. "
        "Un cluster ne constitue pas un jugement sur un étudiant.")

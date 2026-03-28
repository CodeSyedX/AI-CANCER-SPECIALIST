import streamlit as st
import pandas as pd
import numpy as np
from rdkit import Chem
from rdkit.Chem import Draw
import tensorflow as tf
from tensorflow.keras.models import load_model

# --- PAGE CONFIG ---
st.set_page_config(page_title="Doctor AI: Precision Oncology", layout="wide")

st.title("🩺 Doctor AI: Personalized Cancer Treatment")
st.markdown("---")

# --- DATA & MODEL LOADING ---
@st.cache_resource
def load_assets():
    # Loading your saved CSV and encoded fingerprints
    df = pd.read_csv("EGFR_compounds.csv")
    # Note: In a real app, you'd load the pre-trained 'doctor_ann' and 'stager'
    # For this demo, we assume they are accessible or re-initialized
    return df

df = load_assets()

# --- SIDEBAR: PATIENT BIO-MARKERS ---
st.sidebar.header("Patient Biometric Inputs")
egfr = st.sidebar.slider("EGFR Expression Level", 0.0, 1.0, 0.5)
her2 = st.sidebar.slider("HER2 Expression Level", 0.0, 1.0, 0.5)
brca = st.sidebar.selectbox("BRCA1 Mutation Status", options=[0, 1], format_func=lambda x: "Positive" if x==1 else "Negative")

# --- MAIN DASHBOARD ---
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📋 Clinical Diagnosis")
    
    # Simple logic for visual staging (since models need to be in memory)
    combined_score = (egfr + her2 + brca) / 3
    stage = int(np.clip(combined_score * 4 + 1, 1, 4))
    
    st.metric(label="Predicted Cancer Severity", value=f"Stage {stage}")
    
    if stage >= 3:
        st.error("Priority: High Aggression Treatment Required")
    else:
        st.success("Priority: Standard Monitoring / Early Intervention")

with col2:
    st.subheader("💉 Recommended Injection")
    
    # Placeholder for the ANN Prediction logic
    # In your local VS Code, you would call: doctor_ann.predict(...)
    # Here we show the top drug based on your previous potent result
    best_drug_id = "CHEMBL63786" 
    best_smiles = df[df['molecule_chembl_id'] == best_drug_id]['smiles'].values[0]
    potency = 10.98 if stage > 2 else 8.45
    
    st.write(f"**Compound ID:** {best_drug_id}")
    st.write(f"**Predicted pIC50:** {potency}")
    
    # Render Molecule Image
    mol = Chem.MolFromSmiles(best_smiles)
    img = Draw.MolToImage(mol)
    st.image(img, caption=f"Chemical Structure of {best_drug_id}", use_container_width=True)

# --- POTENCY MAP ---
st.markdown("---")
st.subheader("📊 Potency Analysis")
chart_data = pd.DataFrame({
    "Protein": ["EGFR", "HER2", "BRCA1"],
    "Impact Score": [egfr * 10, her2 * 5, brca * 8]
})
st.bar_chart(chart_data, x="Protein", y="Impact Score")
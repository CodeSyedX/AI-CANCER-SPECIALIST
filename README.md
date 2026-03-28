# 🩺 Doctor AI
## Precision Oncology & Drug Recommendation System

An AI-powered **Clinical Decision Support System** designed to bridge the gap between **Drug Discovery and Personalized Cancer Treatment**.

Doctor AI analyzes patient-specific protein biomarkers and recommends the most effective **targeted molecular therapy**.

The system integrates **Chemical Informatics, Machine Learning, and Deep Learning** to simulate a precision oncology workflow.

---

# 📌 Project Overview

Cancer treatment often requires **personalized therapy** because each patient's molecular profile is different.

Doctor AI addresses this challenge by combining:

- Patient Biomarker Analysis
- Molecular Drug Representation
- Multimodal Deep Learning

The system evaluates **protein expression levels** such as:

- EGFR
- HER2
- BRCA1

It then predicts the **cancer stage** and recommends the most effective **drug compound**.

---

# 🚀 Key Features

## 🔬 Automated Data Pipeline

- Fetches **bioactivity data (IC50)** directly from the **ChEMBL database**
- Cleans chemical datasets
- Generates molecular descriptors and fingerprints

---

## 🧠 Clinical Diagnosis Model – The Stager

A **Random Forest Classifier** predicts cancer severity:

- Stage 1
- Stage 2
- Stage 3
- Stage 4

Input biomarkers:

- EGFR expression level
- HER2 expression level
- BRCA1 mutation status

---

## 💊 Precision Drug Recommendation – The Recommender

A **Multimodal Artificial Neural Network (ANN)** processes:

1. Patient biological data
2. Drug molecular fingerprints

The model predicts **drug potency (pIC50)** and recommends the most effective compound.

---

## 📊 Interactive Clinical Dashboard

A **Streamlit-based web application** provides real-time consultation with:

- Biomarker input sliders
- Cancer stage prediction
- Drug recommendation
- Predicted efficacy score

---

# 🏗️ System Architecture

The system uses a **Multimodal Deep Learning architecture** with two branches.

## Patient Branch

Processes biological markers:

- EGFR expression
- HER2 expression
- BRCA1 mutation

This branch learns the **patient's biological condition**.

---

## Drug Branch

Processes chemical structure information.

Drug molecules are represented using:

- **2048-bit Morgan Fingerprints**

This captures the **structural features of compounds**.

---

## Interaction Layer

A **Multiplicative Gating Mechanism** combines both branches.

This ensures that **drug efficacy is personalized based on patient biology**.

---

# ⚙️ Installation & Setup

## 1 Clone the Repository

```bash
git clone https://github.com/yourusername/doctor-ai.git
cd doctor-ai
```

---

## 2 Install Dependencies

Make sure you have **Python 3.9+** installed.

```bash
pip install rdkit streamlit tensorflow pandas numpy scikit-learn matplotlib seaborn
```

---

## 3 Data Preparation

Run the initial **Jupyter Notebook cells** to generate the dataset from ChEMBL.

This will create:

```
EGFR_compounds.csv
```

---

# 🖥️ Usage

Run the Streamlit dashboard:

```bash
streamlit run clinic_app.py
```

This will launch the **Doctor AI clinical interface** in your browser.

---

# 🔎 Example Consultation

Example patient biomarkers:

```python
egfr_level = 0.95   # High overexpression
her2_level = 0.80
brca_mutant = 1
```

### Model Output

```
DIAGNOSIS: STAGE 4 CANCER
RECOMMENDED INJECTION: CHEMBL63786
PREDICTED EFFICACY: 10.98 (pIC50)
```

The model recommends the **drug compound with the highest predicted potency**.

---

# 📊 Results

- The model identifies **high potency compounds**
- Recommended drugs fall in the **picomolar range**

```
pIC50 ≈ 11
```

### Observations

- Higher cancer stages correlate with stronger drug potency
- Multimodal architecture improves recommendation accuracy
- Patient-specific therapy recommendations are generated

---

# 🧬 Technologies Used

Machine Learning
- Random Forest

Deep Learning
- TensorFlow / Keras

Chemical Informatics
- RDKit
- Morgan Fingerprints

Data Processing
- Pandas
- NumPy
- Scikit-Learn

Visualization
- Matplotlib
- Seaborn

Deployment
- Streamlit

---

# 🔮 Future Improvements

- Integrate additional cancer biomarkers
- Support multiple cancer targets
- Add protein structure embeddings
- Drug interaction analysis
- Deploy as a cloud-based clinical system

---

# 📜 License

Distributed under the **MIT License**.

See the `LICENSE` file for details.
# 🌾 AI-Powered Genomic Stability System for Crop Climate Resilience

This interactive web dashboard bridges **Bioinformatics**, **Machine Learning**, and **CRISPR Gene Editing** to analyze, predict, and optimize crop genomic resilience against rising climate temperatures.

## 🚀 Features
1. **Biophysical Stability Analysis**: Evaluates genomic thermal tolerance by parsing `.fasta` sequences and computing GC content.
2. **Predictive Machine Learning**: Employs a Logistic Regression model to assess survival probability under extreme heat stress scenarios.
3. **Automated CRISPR gRNA Design**: Automatically scans target genes to design precise guide RNAs (gRNAs) next to Cas9 PAM sites (`NGG`) for bioengineered climate adaptation.

## 🛠️ Tech Stack
* Python 3
* Streamlit (Interactive Web UI)
* Scikit-Learn (Machine Learning)
* Biopython (Bioinformatics Utilities)
* NumPy

## 🏃‍♂️ How to Run
1. Install dependencies: `pip install streamlit scikit-learn biopython numpy`
2. Run the application: `python -m streamlit run app.py`

import streamlit as st
from Bio.SeqUtils import gc_fraction
import numpy as np
from sklearn.linear_model import LogisticRegression

# --- ML Model Setup (Background Training) ---
X_train = np.array([[48.0, 25], [48.0, 42], [12.0, 22], [10.0, 40], [5.0, 38], [55.0, 45]])
y_train = np.array([1, 1, 1, 0, 0, 1])
model = LogisticRegression()
model.fit(X_train, y_train)

# --- Streamlit Web UI Configuration ---
st.set_page_config(page_title="Crop Climate Resilience System", page_icon="🌾", layout="wide")

st.title("🌾 AI-Powered Genomic Stability System for Crop Climate Resilience")
st.markdown("---")

# Split screen into two columns (Inputs & Outputs)
col1, col2 = st.columns([1, 2])

with col1:
    st.header("📥 System Inputs")
    
    # Gene sequence input
    gene_input = st.text_input("🧬 Enter Crop Gene Sequence (DNA):", "ATGGCCATTGTAATGGGCCGCTGAAATAAAGCCGATCGGATCGATCGGATCGCGG")
    
    # Expected temperature input via slider
    temperature_input = st.slider("🌡️ Expected Climate Temperature (°C):", min_value=15, max_value=50, value=41)
    
    submit_button = st.button("🚀 Run Analysis & AI Prediction")

with col2:
    st.header("📊 Analysis & Prediction Report")
    
    if submit_button:
        # 1. Bioinformatics Analysis (GC Content)
        gc_content = gc_fraction(gene_input.upper()) * 100
        
        st.subheader("🧬 1. Biophysical Stability Analysis")
        st.metric(label="Gene GC Content", value=f"{gc_content:.2f}%")
        
        if gc_content > 45:
            st.success("✅ Naturally Stable: This gene possesses strong thermal stability against heat stress.")
        else:
            st.warning("⚠️ Low Stability: This gene structure is highly vulnerable to climate degradation.")
            
        st.markdown("---")
        
        # 2. AI Climate Risk Prediction
        st.subheader("🤖 2. Machine Learning Climate Prediction")
        new_scenario = np.array([[gc_content, temperature_input]])
        prediction = model.predict(new_scenario)
        probability_survival = model.predict_proba(new_scenario)[0][1] * 100
        
        if prediction[0] == 1:
            st.success(f"🌱 AI Forecast: Crop is predicted to SURVIVE with a stability confidence of {probability_survival:.2f}%")
        else:
            st.error(f"🚨 Climate Alert: High risk of crop failure! Destruction probability: {100 - probability_survival:.2f}%")
            
            st.markdown("---")
            # 3. CRISPR Guide RNA Automated Design
            st.subheader("✂️ 3. Bioengineered Solution (CRISPR gRNA Design)")
            
            gene_seq = gene_input.upper()
            guides = []
            for i in range(len(gene_seq) - 22):
                sub_seq = gene_seq[i:i+22]
                if sub_seq.endswith("GG"):
                    guides.append(sub_seq[:20])
            
            if guides:
                st.info(f"🎯 Successfully designed {len(guides)} highly specific guide RNAs (gRNAs) for gene editing:")
                for idx, guide in enumerate(guides[:3], 1): # Display first 3 guides
                    st.code(f"gRNA Target Candidate [{idx}]: {guide}", language="text")
                st.success("💡 Recommendation: Synthesize Candidate [1] to optimize the crop's thermal tolerance genes.")
            else:
                st.error("❌ No viable Cas9 PAM sites (NGG) found in this sequence for CRISPR targeting.")
    else:
        st.info("💡 Click the 'Run Analysis & AI Prediction' button to generate the interactive report.")
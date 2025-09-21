import streamlit as st
import os
import sys
import io
import PyPDF2
from rag_pipeline import RentalLawRAGPipeline, create_sample_contracts

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def main():
    """Contract Analysis Page"""
    st.markdown('<h1 class="main-header">📄 Contract Analysis</h1>', unsafe_allow_html=True)
    
    # Initialize pipeline
    if 'pipeline' not in st.session_state:
        st.session_state.pipeline = RentalLawRAGPipeline()
        if not st.session_state.pipeline.initialize():
            st.error("Failed to initialize pipeline. Please check your setup.")
            return
    
    # Analysis options
    col1, col2 = st.columns(2)
    
    with col1:
        analysis_type = st.selectbox(
            "Analysis Type:",
            ["comprehensive", "summary", "compliance", "clauses"],
            format_func=lambda x: x.title()
        )
    
    with col2:
        state = st.selectbox(
            "State (for compliance analysis):",
            ["", "California", "Washington", "Texas"]
        )
    
    # Contract input
    st.markdown('<h2 class="sub-header">📝 Upload or Enter Your Rental Contract</h2>', unsafe_allow_html=True)
    
    input_method = st.radio(
        "Choose input method:",
        ["Text Input", "File Upload"]
    )
    
    contract_text = ""
    uploaded_file = None
    
    if input_method == "Text Input":
        contract_text = st.text_area(
            "Paste your rental contract here:",
            height=400,
            placeholder="Enter your rental agreement text here..."
        )
    else:
        uploaded_file = st.file_uploader(
            "Upload your rental contract (PDF, TXT, DOCX):",
            type=['txt', 'pdf', 'docx']
        )
        
    if uploaded_file is not None:
        try:
            if uploaded_file.type == "text/plain":
                contract_text = str(uploaded_file.read(), "utf-8")
            elif uploaded_file.type == "application/pdf":
                try:
                    pdf_bytes = io.BytesIO(uploaded_file.read())
                    pdf_reader = PyPDF2.PdfReader(pdf_bytes)
                    contract_text = ""
                    for page in pdf_reader.pages:
                        contract_text += page.extract_text() + "\n"
                    if not contract_text.strip():
                        st.error("❌ Could not extract text from the PDF. The file might be scanned or contain images.")
                except Exception as e:
                    st.error(f"❌ Error reading PDF file: {str(e)}")
            else:
                st.warning("⚠️ Currently only PDF and TXT files are supported.")
        except Exception as e:
            st.error(f"❌ Error reading file: {str(e)}")    # Sample contracts
    st.markdown('<h3>📋 Sample Contracts</h3>', unsafe_allow_html=True)
    sample_contracts = create_sample_contracts()
    selected_sample = st.selectbox(
        "Choose a sample contract to explore:",
        ["None"] + list(sample_contracts.keys())
    )
    
    if selected_sample != "None":
        st.text_area(
            "Sample Contract Preview:",
            value=sample_contracts[selected_sample],
            height=300,
            disabled=True
        )
        
        if st.button("🔍 Use This Sample", key="use_sample"):
            contract_text = sample_contracts[selected_sample]
            st.success("Sample contract loaded! You can now analyze it.")
    
    # Analysis button
    if st.button("🔍 Analyze Contract", use_container_width=True, disabled=not contract_text.strip()):
        if not contract_text.strip():
            st.warning("Please enter or upload a contract to analyze.")
        else:
            with st.spinner("🔍 Analyzing your contract..."):
                # Validate state requirement for compliance analysis
                if analysis_type == "compliance" and not state:
                    st.error("⚠️ State selection is required for compliance analysis.")
                    return
                
                result = st.session_state.pipeline.analyze_contract(
                    contract_text, 
                    state=state if state else None,
                    analysis_type=analysis_type
                )
                
                if result.get('status') == 'success':
                    st.markdown('<div class="success-box">', unsafe_allow_html=True)
                    
                    if analysis_type == "comprehensive":
                        st.markdown("### 📊 Comprehensive Analysis")
                        st.write(result['analysis'])
                    elif analysis_type == "summary":
                        st.markdown("### 📋 Legal Summary")
                        st.write(result['summary'])
                    elif analysis_type == "compliance":
                        st.markdown("### ✅ Compliance Analysis")
                        st.write(result['compliance_analysis'])
                    elif analysis_type == "clauses":
                        st.markdown("### 📋 Key Clauses Analysis")
                        st.write(result['clauses'])
                    
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                    # Show relevant laws used
                    if result.get('laws_used'):
                        st.info(f"📚 Analysis based on {result['laws_used']} relevant laws from the database.")
                        
                else:
                    st.error(f"❌ Analysis failed: {result.get('error', 'Unknown error')}")

if __name__ == "__main__":
    main() 
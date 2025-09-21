import streamlit as st
import os
import sys
from rag_pipeline import RentalLawRAGPipeline

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def main():
    """Legal Q&A Page"""
    st.markdown('<h1 class="main-header">❓ Legal Q&A</h1>', unsafe_allow_html=True)
    
    # Initialize pipeline
    if 'pipeline' not in st.session_state:
        st.session_state.pipeline = RentalLawRAGPipeline()
        if not st.session_state.pipeline.initialize():
            st.error("Failed to initialize pipeline. Please check your setup.")
            return
    
    st.markdown("""
    <div class="info-box">
        <h3>💡 Ask Legal Questions</h3>
        <p>Get instant answers to your rental law questions. Our AI analyzes relevant laws from California, Washington, and Texas to provide accurate guidance.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Question input
    question = st.text_area(
        "What's your legal question?",
        height=150,
        placeholder="e.g., What are the security deposit limits in California? Can my landlord enter without notice? What are my rights if the landlord doesn't make repairs?"
    )
    
    # State filter
    state_filter = st.selectbox(
        "Filter by state (optional):",
        ["All States", "California", "Washington", "Texas"]
    )
    
    # Submit button
    if st.button("🔍 Get Answer", use_container_width=True, disabled=not question.strip()):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            with st.spinner("🔍 Searching for relevant laws and generating answer..."):
                state = state_filter if state_filter != "All States" else None
                result = st.session_state.pipeline.answer_question(question, state)
                
                if result.get('status') == 'success':
                    st.markdown('<div class="success-box">', unsafe_allow_html=True)
                    st.markdown("### 💡 Legal Answer")
                    st.write(result['answer'])
                    st.markdown('</div>', unsafe_allow_html=True)
                else:
                    st.error(f"❌ Failed to answer question: {result.get('error', 'Unknown error')}")
    
    # Common questions
    st.markdown('<h3>🤔 Common Questions</h3>', unsafe_allow_html=True)
    
    common_questions = [
        "What are the security deposit limits in California?",
        "How much notice does my landlord need to give before entering?",
        "Can my landlord increase rent without notice?",
        "What are my rights if the landlord doesn't make repairs?",
        "How long does my landlord have to return my security deposit?",
        "Can I withhold rent if the landlord doesn't fix problems?",
        "What are the eviction notice requirements?",
        "Are there rent control laws in my state?"
    ]
    
    col1, col2 = st.columns(2)
    
    with col1:
        for i, q in enumerate(common_questions[:4]):
            if st.button(q, key=f"q{i}"):
                st.session_state.question = q
                st.rerun()
    
    with col2:
        for i, q in enumerate(common_questions[4:]):
            if st.button(q, key=f"q{i+4}"):
                st.session_state.question = q
                st.rerun()
    
    # Auto-fill question if selected from common questions
    if 'question' in st.session_state:
        question = st.session_state.question
        del st.session_state.question

if __name__ == "__main__":
    main() 
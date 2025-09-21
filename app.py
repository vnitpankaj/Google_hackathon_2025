import streamlit as st
import os
import json
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from rag_pipeline import RentalLawRAGPipeline, create_sample_contracts
from streamlit_option_menu import option_menu

# Page configuration
st.set_page_config(
    page_title="Rental Law AI Assistant",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    .sub-header {
        font-size: 1.5rem;
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    
    .info-box {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    
    .warning-box {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #ffc107;
        margin: 1rem 0;
    }
    
    .error-box {
        background-color: #f8d7da;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #dc3545;
        margin: 1rem 0;
    }
    
    .metric-card {
        background-color: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 0.5rem 0;
    }
    
    .stButton > button {
        background-color: #1f77b4;
        color: white;
        border-radius: 20px;
        padding: 0.5rem 2rem;
        border: none;
        font-weight: bold;
    }
    
    .stButton > button:hover {
        background-color: #1565c0;
        transform: translateY(-2px);
        transition: all 0.3s ease;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'pipeline' not in st.session_state:
    st.session_state.pipeline = None
if 'initialized' not in st.session_state:
    st.session_state.initialized = False

def initialize_pipeline():
    """Initialize the RAG pipeline"""
    if not st.session_state.initialized:
        with st.spinner("Initializing AI Pipeline..."):
            try:
                # Get API key from environment or user input
                api_key = os.getenv('GOOGLE_API_KEY')
                if not api_key:
                    st.error("⚠️ Google API key not found. Please set the GOOGLE_API_KEY environment variable.")
                    return False
                
                st.session_state.pipeline = RentalLawRAGPipeline(api_key)
                if st.session_state.pipeline.initialize():
                    st.session_state.initialized = True
                    return True
                else:
                    return False
            except Exception as e:
                st.error(f"❌ Failed to initialize pipeline: {str(e)}")
                return False
    return True

def main_dashboard():
    """Main dashboard page"""
    st.markdown('<h1 class="main-header">🏠 Rental Law AI Assistant</h1>', unsafe_allow_html=True)
    
    # Initialize pipeline
    if not initialize_pipeline():
        st.stop()
    
    # Welcome message
    st.markdown("""
    <div class="info-box">
        <h3>🤖 Welcome to Your Rental Law AI Assistant</h3>
        <p>This advanced AI system helps you understand rental contracts and navigate complex legal requirements. 
        Upload your rental agreement or ask legal questions to get instant, reliable guidance.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick stats
    if st.session_state.initialized:
        stats = st.session_state.pipeline.get_database_stats()
        if 'error' not in stats:
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("📚 Total Laws", stats.get('total_documents', 0))
            with col2:
                st.metric("🏛️ States Covered", len(stats.get('states', {})))
            with col3:
                st.metric("📋 Topics", len(stats.get('topics', {})))
            with col4:
                st.metric("🔍 Index Size", stats.get('index_size', 0))
    
    # Navigation buttons
    st.markdown('<h2 class="sub-header">🧭 Navigation</h2>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("📄 Contract Analysis", use_container_width=True):
            st.switch_page("pages/contract_analysis.py")
    
    with col2:
        if st.button("❓ Legal Q&A", use_container_width=True):
            st.switch_page("pages/legal_qa.py")
    
    with col3:
        if st.button("📚 Database", use_container_width=True):
            st.switch_page("pages/database.py")
    
    with col4:
        if st.button("ℹ️ About", use_container_width=True):
            st.switch_page("pages/about.py")
    
    # Sample contracts
    st.markdown('<h2 class="sub-header">📋 Sample Contracts</h2>', unsafe_allow_html=True)
    
    sample_contracts = create_sample_contracts()
    selected_sample = st.selectbox(
        "Choose a sample contract to explore:",
        list(sample_contracts.keys())
    )
    
    if selected_sample:
        st.text_area(
            "Sample Contract Preview:",
            value=sample_contracts[selected_sample],
            height=300,
            disabled=True
        )
        
        if st.button("🔍 Analyze This Sample", key="analyze_sample"):
            with st.spinner("Analyzing sample contract..."):
                result = st.session_state.pipeline.analyze_contract(
                    sample_contracts[selected_sample],
                    analysis_type="summary"
                )
                
                if result.get('status') == 'success':
                    st.markdown('<div class="success-box">', unsafe_allow_html=True)
                    st.markdown("### 📋 Contract Summary")
                    st.write(result['summary'])
                    st.markdown('</div>', unsafe_allow_html=True)
                else:
                    st.error(f"Analysis failed: {result.get('error', 'Unknown error')}")

def contract_analysis_page():
    """Contract analysis page"""
    st.markdown('<h1 class="main-header">📄 Contract Analysis</h1>', unsafe_allow_html=True)
    
    if not initialize_pipeline():
        st.stop()
    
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
            if uploaded_file.type == "text/plain":
                contract_text = str(uploaded_file.read(), "utf-8")
            else:
                st.warning("⚠️ File format not supported yet. Please use text input for now.")
    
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

def legal_qa_page():
    """Legal Q&A page"""
    st.markdown('<h1 class="main-header">❓ Legal Q&A</h1>', unsafe_allow_html=True)
    
    if not initialize_pipeline():
        st.stop()
    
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

def database_page():
    """Database information page"""
    st.markdown('<h1 class="main-header">📚 Law Database</h1>', unsafe_allow_html=True)
    
    if not initialize_pipeline():
        st.stop()
    
    # Database statistics
    stats = st.session_state.pipeline.get_database_stats()
    
    if 'error' in stats:
        st.error(f"❌ {stats['error']}")
        return
    
    # Statistics overview
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("📚 Total Documents", stats['total_documents'])
    with col2:
        st.metric("🏛️ States Covered", len(stats['states']))
    with col3:
        st.metric("🔍 Index Size", stats['index_size'])
    
    # State distribution chart
    st.markdown('<h2 class="sub-header">📊 State Distribution</h2>', unsafe_allow_html=True)
    
    if stats['states']:
        fig = px.pie(
            values=list(stats['states'].values()),
            names=list(stats['states'].keys()),
            title="Laws by State"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Topic distribution
    st.markdown('<h2 class="sub-header">📋 Topic Distribution</h2>', unsafe_allow_html=True)
    
    if stats['topics']:
        # Sort topics by count
        sorted_topics = sorted(stats['topics'].items(), key=lambda x: x[1], reverse=True)
        topic_names, topic_counts = zip(*sorted_topics)
        
        fig = px.bar(
            x=topic_names,
            y=topic_counts,
            title="Laws by Topic",
            labels={'x': 'Topic', 'y': 'Count'}
        )
        fig.update_xaxes(tickangle=45)
        st.plotly_chart(fig, use_container_width=True)
    
    # Search functionality
    st.markdown('<h2 class="sub-header">🔍 Search Laws</h2>', unsafe_allow_html=True)
    
    search_query = st.text_input("Search for specific laws:")
    search_state = st.selectbox(
        "Filter by state:",
        ["All States", "California", "Washington", "Texas"]
    )
    
    if st.button("🔍 Search", use_container_width=True):
        if search_query:
            with st.spinner("Searching..."):
                state = search_state if search_state != "All States" else None
                results = st.session_state.pipeline.search_laws(search_query, state, k=5)
                
                if results:
                    st.markdown("### 📋 Search Results")
                    for i, result in enumerate(results, 1):
                        with st.expander(f"Result {i}: {result['metadata']['topic']} ({result['metadata']['state']})"):
                            st.write(f"**Relevance Score:** {result['score']:.3f}")
                            st.write(f"**State:** {result['metadata']['state']}")
                            st.write(f"**Topic:** {result['metadata']['topic']}")
                            st.write("**Content:**")
                            st.write(result['document'][:500] + "..." if len(result['document']) > 500 else result['document'])
                else:
                    st.warning("No results found for your search query.")

def about_page():
    """About page"""
    st.markdown('<h1 class="main-header">ℹ️ About</h1>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
        <h3>🤖 About Rental Law AI Assistant</h3>
        <p>This advanced AI-powered platform provides comprehensive rental law analysis and guidance for California, Washington, and Texas.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Features
    st.markdown('<h2 class="sub-header">✨ Key Features</h2>', unsafe_allow_html=True)
    
    features = [
        "🔍 **Advanced RAG Pipeline**: Combines vector search with AI analysis",
        "📚 **Comprehensive Law Database**: Covers rental laws from 3 states",
        "🤖 **AI-Powered Analysis**: Uses Gemini 1.5 Flash for intelligent insights",
        "📄 **Contract Analysis**: Multiple analysis types (comprehensive, summary, compliance, clauses)",
        "❓ **Legal Q&A**: Get instant answers to rental law questions",
        "🔒 **Privacy-First**: Your data stays private and secure",
        "📊 **Visual Analytics**: Interactive charts and statistics",
        "🎯 **State-Specific**: Tailored analysis for California, Washington, and Texas"
    ]
    
    for feature in features:
        st.markdown(f"- {feature}")
    
    # Technology stack
    st.markdown('<h2 class="sub-header">🛠️ Technology Stack</h2>', unsafe_allow_html=True)
    
    tech_stack = {
        "🤖 AI Model": "Google Gemini 1.5 Flash",
        "🔍 Vector Database": "FAISS with all-MiniLM-L6-v2 embeddings",
        "🌐 Web Framework": "Streamlit",
        "📊 Data Visualization": "Plotly",
        "🐍 Programming Language": "Python",
        "📚 Data Sources": "Rental law databases and legal resources"
    }
    
    for tech, desc in tech_stack.items():
        st.markdown(f"**{tech}:** {desc}")
    
    # Disclaimer
    st.markdown('<h2 class="sub-header">⚠️ Legal Disclaimer</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="warning-box">
        <p><strong>Important:</strong> This AI assistant provides general information and analysis for educational purposes only. 
        It is not a substitute for professional legal advice. Always consult with a qualified attorney for specific legal matters.</p>
        
        <p>The information provided may not be complete, accurate, or up-to-date. Laws change frequently, and this tool may not reflect the most current legal developments.</p>
        
        <p>Use this tool responsibly and always verify important legal information with qualified professionals.</p>
    </div>
    """, unsafe_allow_html=True)

# Main navigation
def main():
    # Sidebar navigation
    with st.sidebar:
        st.markdown("## 🧭 Navigation")
        
        selected = option_menu(
            menu_title=None,
            options=["🏠 Dashboard", "📄 Contract Analysis", "❓ Legal Q&A", "📚 Database", "ℹ️ About"],
            icons=["house", "file-text", "question-circle", "database", "info-circle"],
            menu_icon="cast",
            default_index=0,
        )
    
    # Page routing
    if selected == "🏠 Dashboard":
        main_dashboard()
    elif selected == "📄 Contract Analysis":
        contract_analysis_page()
    elif selected == "❓ Legal Q&A":
        legal_qa_page()
    elif selected == "📚 Database":
        database_page()
    elif selected == "ℹ️ About":
        about_page()

if __name__ == "__main__":
    main() 
import streamlit as st
import os
import sys

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def main():
    """About Page"""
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
    
    # Contact
    st.markdown('<h2 class="sub-header">📞 Contact</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    For questions or support, please open an issue in the repository or contact the development team.
    
    **Built with ❤️ for the legal tech community**
    """)

if __name__ == "__main__":
    main() 
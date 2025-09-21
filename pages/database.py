import streamlit as st
import os
import sys
import plotly.express as px
from rag_pipeline import RentalLawRAGPipeline

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def main():
    """Database Page"""
    st.markdown('<h1 class="main-header">📚 Law Database</h1>', unsafe_allow_html=True)
    
    # Initialize pipeline
    if 'pipeline' not in st.session_state:
        st.session_state.pipeline = RentalLawRAGPipeline()
        if not st.session_state.pipeline.initialize():
            st.error("Failed to initialize pipeline. Please check your setup.")
            return
    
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
        else:
            st.warning("Please enter a search query.")

if __name__ == "__main__":
    main() 
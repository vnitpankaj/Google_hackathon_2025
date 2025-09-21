import os
import json
from typing import Dict, List, Optional, Tuple
from vector_database import RentalLawVectorDB
from gemini_analyzer import RentalContractAnalyzer
import streamlit as st

class RentalLawRAGPipeline:
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the RAG pipeline for rental law analysis
        
        Args:
            api_key: Google Gemini API key
        """
        self.vector_db = RentalLawVectorDB()
        self.analyzer = RentalContractAnalyzer(api_key)
        self.initialized = False
        
    def initialize(self) -> bool:
        """Initialize the pipeline by loading the vector database"""
        try:
            # Try to load existing index
            if not self.vector_db.load_index():
                # If no index exists, build it
                if os.path.exists("rental_laws_data.json"):
                    self.vector_db.build_index()
                else:
                    st.error("No rental law data found. Please run data_collector.py first to collect data.")
                    return False
            
            self.initialized = True
            return True
            
        except Exception as e:
            st.error(f"Error initializing pipeline: {str(e)}")
            return False
    
    def analyze_contract(self, contract_text: str, state: Optional[str] = None, 
                        analysis_type: str = "comprehensive") -> Dict:
        """
        Analyze a rental contract using the RAG pipeline
        
        Args:
            contract_text: The rental contract to analyze
            state: Specific state to focus on (optional)
            analysis_type: Type of analysis ("comprehensive", "summary", "compliance", "clauses")
            
        Returns:
            Dictionary containing analysis results
        """
        if not self.initialized:
            return {"error": "Pipeline not initialized"}
        
        try:
            # Extract key terms from contract for search
            search_terms = self._extract_search_terms(contract_text)
            
            # Search for relevant laws
            if state:
                relevant_laws = self.vector_db.search_by_state(search_terms, state, k=5)
            else:
                relevant_laws = self.vector_db.search(search_terms, k=5)
            
            # Perform analysis based on type
            if analysis_type == "comprehensive":
                return self.analyzer.analyze_contract_with_laws(contract_text, relevant_laws)
            elif analysis_type == "summary":
                return self.analyzer.generate_legal_summary(contract_text)
            elif analysis_type == "compliance":
                if not state:
                    return {"error": "State is required for compliance analysis"}
                return self.analyzer.check_compliance(contract_text, state, relevant_laws)
            elif analysis_type == "clauses":
                return self.analyzer.extract_key_clauses(contract_text)
            else:
                return {"error": f"Unknown analysis type: {analysis_type}"}
                
        except Exception as e:
            return {"error": f"Analysis failed: {str(e)}"}
    
    def answer_question(self, question: str, state: Optional[str] = None) -> Dict:
        """
        Answer legal questions using the RAG pipeline
        
        Args:
            question: The legal question to answer
            state: Specific state to focus on (optional)
            
        Returns:
            Dictionary containing the answer
        """
        if not self.initialized:
            return {"error": "Pipeline not initialized"}
        
        try:
            # Search for relevant laws
            if state:
                relevant_laws = self.vector_db.search_by_state(question, state, k=5)
            else:
                relevant_laws = self.vector_db.search(question, k=5)
            
            return self.analyzer.answer_legal_question(question, relevant_laws)
            
        except Exception as e:
            return {"error": f"Failed to answer question: {str(e)}"}
    
    def get_available_states(self) -> List[str]:
        """Get list of available states in the database"""
        if not self.initialized:
            return []
        
        stats = self.vector_db.get_statistics()
        return list(stats.get('states', {}).keys())
    
    def get_database_stats(self) -> Dict:
        """Get statistics about the database"""
        if not self.initialized:
            return {"error": "Pipeline not initialized"}
        
        return self.vector_db.get_statistics()
    
    def _extract_search_terms(self, contract_text: str) -> str:
        """
        Extract key search terms from contract text
        This is a simple implementation - could be enhanced with NLP
        """
        # Common rental contract terms
        key_terms = [
            "rent", "deposit", "lease", "eviction", "notice", "utilities",
            "maintenance", "repairs", "pets", "guests", "sublet", "termination",
            "late fees", "security deposit", "monthly rent", "lease term"
        ]
        
        # Find terms that appear in the contract
        found_terms = []
        contract_lower = contract_text.lower()
        
        for term in key_terms:
            if term in contract_lower:
                found_terms.append(term)
        
        # If no specific terms found, use the first few sentences
        if not found_terms:
            sentences = contract_text.split('.')[:3]
            return ' '.join(sentences)
        
        return ' '.join(found_terms)
    
    def search_laws(self, query: str, state: Optional[str] = None, k: int = 5) -> List[Dict]:
        """
        Search for relevant laws
        
        Args:
            query: Search query
            state: Specific state to search in
            k: Number of results
            
        Returns:
            List of relevant laws
        """
        if not self.initialized:
            return []
        
        try:
            if state:
                return self.vector_db.search_by_state(query, state, k)
            else:
                return self.vector_db.search(query, k)
        except Exception as e:
            st.error(f"Search failed: {str(e)}")
            return []

def create_sample_contracts() -> Dict[str, str]:
    """Create sample rental contracts for testing"""
    return {
        "California Sample": """
RENTAL AGREEMENT - CALIFORNIA

This agreement is made between ABC Properties (Landlord) and John Smith (Tenant) for the rental of 123 Oak Street, Los Angeles, CA.

TERMS:
1. Monthly Rent: $2,500, due on the 1st of each month
2. Security Deposit: $3,000 (2 months rent)
3. Lease Term: 12 months, beginning January 1, 2024
4. Utilities: Tenant pays electricity, gas, and internet
5. Pets: Allowed with $500 pet deposit
6. Late Fee: $50 if rent is more than 5 days late
7. Entry Notice: 24 hours written notice required
8. Maintenance: Landlord responsible for major repairs
9. Subletting: Not allowed without written permission
10. Termination: 30 days notice required
        """,
        
        "Texas Sample": """
RENTAL AGREEMENT - TEXAS

This agreement is made between Lone Star Properties (Landlord) and Maria Garcia (Tenant) for the rental of 456 Pine Avenue, Austin, TX.

TERMS:
1. Monthly Rent: $1,800, due on the 1st of each month
2. Security Deposit: $1,800 (1 month rent)
3. Lease Term: 6 months, beginning March 1, 2024
4. Utilities: Landlord pays water and trash, tenant pays electricity
5. Pets: Not allowed
6. Late Fee: $100 if rent is more than 3 days late
7. Entry Notice: 24 hours notice required
8. Maintenance: Tenant responsible for minor repairs under $100
9. Subletting: Allowed with landlord approval
10. Termination: 60 days notice required
        """,
        
        "Washington Sample": """
RENTAL AGREEMENT - WASHINGTON

This agreement is made between Emerald City Rentals (Landlord) and David Johnson (Tenant) for the rental of 789 Maple Drive, Seattle, WA.

TERMS:
1. Monthly Rent: $2,200, due on the 1st of each month
2. Security Deposit: $2,200 (1 month rent)
3. Lease Term: 12 months, beginning April 1, 2024
4. Utilities: Tenant pays all utilities
5. Pets: Allowed with $300 pet deposit and $25 monthly pet rent
6. Late Fee: $75 if rent is more than 5 days late
7. Entry Notice: 48 hours notice required
8. Maintenance: Landlord responsible for all repairs
9. Subletting: Not allowed
10. Termination: 20 days notice required
        """
    }

def main():
    """Test the RAG pipeline"""
    # Initialize pipeline
    pipeline = RentalLawRAGPipeline()
    
    if pipeline.initialize():
        print("Pipeline initialized successfully!")
        
        # Get database stats
        stats = pipeline.get_database_stats()
        print(f"Database stats: {stats}")
        
        # Test with sample contract
        sample_contracts = create_sample_contracts()
        california_contract = sample_contracts["California Sample"]
        
        print("\nTesting contract analysis...")
        result = pipeline.analyze_contract(california_contract, state="California")
        print(f"Analysis result: {result}")
        
    else:
        print("Failed to initialize pipeline")

if __name__ == "__main__":
    main() 
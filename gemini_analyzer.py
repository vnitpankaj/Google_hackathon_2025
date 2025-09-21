"""
Gemini AI Analyzer for Rental Contract Analysis
This module provides AI-powered analysis using Google's Gemini model.
"""

import os
import json
from typing import Dict, List, Optional, Any
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class RentalContractAnalyzer:
    """
    AI-powered rental contract analyzer using Google Gemini
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Gemini analyzer
        
        Args:
            api_key: Google Gemini API key (if not provided, will use environment variable)
        """
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY')
        if not self.api_key:
            raise ValueError("Google API key is required. Set GOOGLE_API_KEY environment variable or pass api_key parameter.")
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        
        # Initialize the model
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Generation config for consistent responses
        self.generation_config = {
            'temperature': 0.3,
            'top_p': 0.8,
            'top_k': 40,
            'max_output_tokens': 2048,
        }
    
    def analyze_contract_with_laws(self, contract_text: str, relevant_laws: List[Dict]) -> Dict:
        """
        Perform comprehensive analysis of a rental contract with relevant laws
        
        Args:
            contract_text: The rental contract text
            relevant_laws: List of relevant laws from the database
            
        Returns:
            Dictionary with analysis results
        """
        try:
            # Prepare context from relevant laws
            laws_context = self._format_laws_context(relevant_laws)
            
            prompt = f"""
            As a legal expert specializing in rental law, provide a comprehensive analysis of the following rental contract.
            
            Use the following relevant laws as context:
            {laws_context}
            
            Contract to analyze:
            {contract_text}
            
            Please provide a comprehensive analysis covering:
            1. Key contract terms and clauses
            2. Potential legal issues or red flags
            3. Compliance with relevant rental laws
            4. Tenant rights and protections
            5. Landlord obligations and responsibilities
            6. Recommendations for improvement
            
            Format your response as a detailed analysis that a tenant or landlord can understand.
            """
            
            response = self.model.generate_content(
                prompt,
                generation_config=self.generation_config
            )
            
            return {
                'status': 'success',
                'analysis': response.text,
                'laws_used': len(relevant_laws)
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': f"Analysis failed: {str(e)}"
            }
    
    def generate_legal_summary(self, contract_text: str) -> Dict:
        """
        Generate a concise legal summary of the contract
        
        Args:
            contract_text: The rental contract text
            
        Returns:
            Dictionary with summary results
        """
        try:
            prompt = f"""
            As a legal expert, provide a concise summary of this rental contract.
            Focus on the most important terms that tenants and landlords should understand.
            
            Contract:
            {contract_text}
            
            Please provide a summary covering:
            1. Rent amount and payment terms
            2. Lease duration and renewal terms
            3. Security deposit details
            4. Key tenant responsibilities
            5. Key landlord responsibilities
            6. Important restrictions or rules
            7. Termination conditions
            
            Keep the summary clear and accessible to non-lawyers.
            """
            
            response = self.model.generate_content(
                prompt,
                generation_config=self.generation_config
            )
            
            return {
                'status': 'success',
                'summary': response.text
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': f"Summary generation failed: {str(e)}"
            }
    
    def check_compliance(self, contract_text: str, state: str, relevant_laws: List[Dict]) -> Dict:
        """
        Check contract compliance with state laws
        
        Args:
            contract_text: The rental contract text
            state: State to check compliance for
            relevant_laws: List of relevant state laws
            
        Returns:
            Dictionary with compliance analysis
        """
        try:
            laws_context = self._format_laws_context(relevant_laws)
            
            prompt = f"""
            As a legal expert specializing in {state} rental law, analyze this contract for compliance with state laws.
            
            Relevant {state} rental laws:
            {laws_context}
            
            Contract to analyze:
            {contract_text}
            
            Please provide a compliance analysis covering:
            1. Areas where the contract complies with {state} law
            2. Potential violations or non-compliance issues
            3. Missing required disclosures or clauses
            4. Recommendations to ensure full compliance
            5. Risk assessment for landlords and tenants
            
            Be specific about which laws apply and how the contract should be modified if needed.
            """
            
            response = self.model.generate_content(
                prompt,
                generation_config=self.generation_config
            )
            
            return {
                'status': 'success',
                'compliance_analysis': response.text,
                'state': state,
                'laws_used': len(relevant_laws)
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': f"Compliance check failed: {str(e)}"
            }
    
    def extract_key_clauses(self, contract_text: str) -> Dict:
        """
        Extract and analyze key clauses from the contract
        
        Args:
            contract_text: The rental contract text
            
        Returns:
            Dictionary with key clauses analysis
        """
        try:
            prompt = f"""
            As a legal expert, identify and analyze the key clauses in this rental contract.
            
            Contract:
            {contract_text}
            
            Please identify and explain:
            1. Rent and Payment Terms
            2. Security Deposit Clause
            3. Lease Duration and Renewal
            4. Maintenance and Repairs
            5. Pet Policy
            6. Guest Policy
            7. Subletting Terms
            8. Termination and Eviction
            9. Late Fees and Penalties
            10. Utilities and Services
            
            For each clause, provide:
            - The specific text (if present)
            - What it means in plain language
            - Whether it's favorable to tenant or landlord
            - Any potential concerns
            """
            
            response = self.model.generate_content(
                prompt,
                generation_config=self.generation_config
            )
            
            return {
                'status': 'success',
                'clauses': response.text
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': f"Clause extraction failed: {str(e)}"
            }
    
    def answer_legal_question(self, question: str, relevant_laws: List[Dict]) -> Dict:
        """
        Answer a legal question using relevant laws
        
        Args:
            question: The legal question to answer
            relevant_laws: List of relevant laws from the database
            
        Returns:
            Dictionary with the answer
        """
        try:
            laws_context = self._format_laws_context(relevant_laws)
            
            prompt = f"""
            As a legal expert specializing in rental law, answer the following question using the provided legal context.
            
            Relevant laws and regulations:
            {laws_context}
            
            Question: {question}
            
            Please provide:
            1. A clear, direct answer to the question
            2. The legal basis for your answer
            3. Any important exceptions or variations by state
            4. Practical advice for tenants or landlords
            5. When to consult with a lawyer
            
            Make your answer accessible to non-lawyers while being legally accurate.
            """
            
            response = self.model.generate_content(
                prompt,
                generation_config=self.generation_config
            )
            
            return {
                'status': 'success',
                'answer': response.text,
                'laws_used': len(relevant_laws)
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': f"Question answering failed: {str(e)}"
            }
    
    def _format_laws_context(self, relevant_laws: List[Dict]) -> str:
        """
        Format relevant laws into context string for prompts
        
        Args:
            relevant_laws: List of law documents with metadata
            
        Returns:
            Formatted context string
        """
        if not relevant_laws:
            return "No specific laws found in the database."
        
        context_parts = []
        for i, law in enumerate(relevant_laws, 1):
            # Handle different possible structures of law documents
            if isinstance(law, dict):
                if 'document' in law and 'metadata' in law:
                    # Standard format from vector database
                    state = law['metadata'].get('state', 'Unknown')
                    topic = law['metadata'].get('topic', 'General')
                    document = law['document']
                elif 'content' in law:
                    # Alternative format
                    state = law.get('state', 'Unknown')
                    topic = law.get('topic', 'General')
                    document = law['content']
                else:
                    # Fallback - treat the whole dict as content
                    state = 'Unknown'
                    topic = 'General'
                    document = str(law)
            else:
                # If it's just a string
                state = 'Unknown'
                topic = 'General'
                document = str(law)
            
            context_parts.append(f"""
Law {i} ({state} - {topic}):
{document}
---""")
        
        return "\n".join(context_parts)
    
    def test_connection(self) -> bool:
        """
        Test the connection to Gemini API
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            response = self.model.generate_content(
                "Test connection. Please respond with 'Connection successful.'",
                generation_config={'max_output_tokens': 10}
            )
            return "successful" in response.text.lower()
        except Exception:
            return False


def main():
    """Test the analyzer"""
    try:
        analyzer = RentalContractAnalyzer()
        
        if analyzer.test_connection():
            print("✅ Gemini analyzer initialized successfully!")
            
            # Test with sample contract
            sample_contract = """
            RESIDENTIAL LEASE AGREEMENT
            
            This lease agreement is between John Doe (Landlord) and Jane Smith (Tenant).
            
            Property: 123 Main St, Anytown, CA 90210
            Rent: $2,000 per month, due on the 1st of each month
            Security Deposit: $4,000
            Lease Term: 12 months starting January 1, 2024
            
            Tenant agrees to pay rent on time and maintain the property in good condition.
            No pets allowed without written permission.
            """
            
            print("\n🧪 Testing contract summary...")
            result = analyzer.generate_legal_summary(sample_contract)
            if result['status'] == 'success':
                print("✅ Summary generation successful!")
                print(f"Summary preview: {result['summary'][:100]}...")
            else:
                print(f"❌ Summary failed: {result['error']}")
                
        else:
            print("❌ Connection test failed")
            
    except Exception as e:
        print(f"❌ Analyzer initialization failed: {e}")


if __name__ == "__main__":
    main()

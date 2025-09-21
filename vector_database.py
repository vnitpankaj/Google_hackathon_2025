import faiss
import numpy as np
import json
import pickle
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Tuple, Optional
import os

class RentalLawVectorDB:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2", index_path: str = "rental_laws_index"):
        """
        Initialize the vector database for rental laws
        
        Args:
            model_name: Name of the sentence transformer model
            index_path: Path to save/load the FAISS index
        """
        self.model_name = model_name
        self.index_path = index_path
        self.embedding_model = SentenceTransformer(model_name)
        self.index = None
        self.documents = []
        self.metadata = []
        
    def load_data(self, data_file: str = "rental_laws_data.json") -> Dict:
        """Load rental law data from JSON file"""
        if not os.path.exists(data_file):
            raise FileNotFoundError(f"Data file {data_file} not found. Please run data_collector.py first.")
        
        with open(data_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def prepare_documents(self, data: Dict) -> Tuple[List[str], List[Dict]]:
        """Prepare documents and metadata for vectorization"""
        documents = []
        metadata = []
        
        for state, state_data in data.items():
            if 'laws' not in state_data or not state_data['laws']:
                continue
                
            for law_section in state_data['laws']:
                if 'content' not in law_section or not law_section['content'].strip():
                    continue
                
                # Create document text
                doc_text = f"State: {state}\nTopic: {law_section.get('topic', 'General')}\n\n{law_section['content']}"
                documents.append(doc_text)
                
                # Create metadata
                meta = {
                    'state': state,
                    'topic': law_section.get('topic', 'General'),
                    'content_length': len(law_section['content']),
                    'source_url': state_data.get('source_url', ''),
                    'extracted_at': state_data.get('extracted_at', '')
                }
                metadata.append(meta)
        
        return documents, metadata
    
    def build_index(self, data_file: str = "rental_laws_data.json") -> None:
        """Build FAISS index from rental law data"""
        print("Loading rental law data...")
        data = self.load_data(data_file)
        
        print("Preparing documents...")
        self.documents, self.metadata = self.prepare_documents(data)
        
        if not self.documents:
            raise ValueError("No documents found to index")
        
        print(f"Creating embeddings for {len(self.documents)} documents...")
        embeddings = self.embedding_model.encode(self.documents, show_progress_bar=True)
        
        # Normalize embeddings for cosine similarity
        faiss.normalize_L2(embeddings)
        
        # Create FAISS index
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity
        self.index.add(embeddings.astype('float32'))
        
        print(f"Index built with {self.index.ntotal} vectors")
        
        # Save index and metadata
        self.save_index()
    
    def save_index(self) -> None:
        """Save FAISS index and metadata"""
        if self.index is not None:
            faiss.write_index(self.index, f"{self.index_path}.faiss")
            
            # Save metadata
            with open(f"{self.index_path}_metadata.pkl", 'wb') as f:
                pickle.dump({
                    'documents': self.documents,
                    'metadata': self.metadata
                }, f)
            
            print(f"Index saved to {self.index_path}.faiss")
    
    def load_index(self) -> bool:
        """Load existing FAISS index and metadata"""
        try:
            if os.path.exists(f"{self.index_path}.faiss") and os.path.exists(f"{self.index_path}_metadata.pkl"):
                self.index = faiss.read_index(f"{self.index_path}.faiss")
                
                with open(f"{self.index_path}_metadata.pkl", 'rb') as f:
                    data = pickle.load(f)
                    self.documents = data['documents']
                    self.metadata = data['metadata']
                
                print(f"Index loaded with {self.index.ntotal} vectors")
                return True
            else:
                print("No existing index found")
                return False
        except Exception as e:
            print(f"Error loading index: {e}")
            return False
    
    def search(self, query: str, k: int = 5) -> List[Dict]:
        """
        Search for relevant rental laws
        
        Args:
            query: Search query
            k: Number of results to return
            
        Returns:
            List of dictionaries containing search results
        """
        if self.index is None:
            raise ValueError("Index not initialized. Please build or load the index first.")
        
        # Encode query
        query_embedding = self.embedding_model.encode([query])
        faiss.normalize_L2(query_embedding)
        
        # Search
        scores, indices = self.index.search(query_embedding.astype('float32'), k)
        
        results = []
        for i, (score, idx) in enumerate(zip(scores[0], indices[0])):
            if idx < len(self.documents):
                result = {
                    'rank': i + 1,
                    'score': float(score),
                    'document': self.documents[idx],
                    'metadata': self.metadata[idx]
                }
                results.append(result)
        
        return results
    
    def search_by_state(self, query: str, state: str, k: int = 5) -> List[Dict]:
        """Search for relevant laws in a specific state"""
        all_results = self.search(query, k * 3)  # Get more results to filter
        
        # Filter by state
        state_results = [r for r in all_results if r['metadata']['state'].lower() == state.lower()]
        
        return state_results[:k]
    
    def get_statistics(self) -> Dict:
        """Get statistics about the indexed data"""
        if not self.documents:
            return {"error": "No data indexed"}
        
        states = {}
        topics = {}
        
        for meta in self.metadata:
            state = meta['state']
            topic = meta['topic']
            
            states[state] = states.get(state, 0) + 1
            topics[topic] = topics.get(topic, 0) + 1
        
        return {
            "total_documents": len(self.documents),
            "states": states,
            "topics": topics,
            "index_size": self.index.ntotal if self.index else 0
        }

def main():
    """Test the vector database"""
    db = RentalLawVectorDB()
    
    # Try to load existing index
    if not db.load_index():
        print("Building new index...")
        db.build_index()
    
    # Test search
    test_queries = [
        "security deposit limits",
        "eviction notice requirements",
        "rent control laws",
        "tenant rights for repairs"
    ]
    
    print("\n" + "="*50)
    print("TESTING SEARCH FUNCTIONALITY")
    print("="*50)
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        results = db.search(query, k=3)
        
        for result in results:
            print(f"  Score: {result['score']:.3f}")
            print(f"  State: {result['metadata']['state']}")
            print(f"  Topic: {result['metadata']['topic']}")
            print(f"  Content: {result['document'][:200]}...")
            print()
    
    # Print statistics
    stats = db.get_statistics()
    print("\n" + "="*50)
    print("DATABASE STATISTICS")
    print("="*50)
    print(f"Total documents: {stats['total_documents']}")
    print(f"States: {stats['states']}")
    print(f"Topics: {stats['topics']}")

if __name__ == "__main__":
    main() 
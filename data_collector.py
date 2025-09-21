import requests
from bs4 import BeautifulSoup
import json
import re
from typing import Dict, List
import time

class RentalLawDataCollector:
    def __init__(self):
        self.base_url = "https://www.rentecdirect.com/blog/california-landlord-tenant-laws/"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
    def extract_state_laws(self, state_name: str) -> Dict:
        """Extract rental laws for a specific state from the webpage"""
        try:
            response = self.session.get(self.base_url)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find the main content area
            content = soup.find('div', class_='entry-content') or soup.find('article') or soup.find('main')
            
            if not content:
                return {"state": state_name, "laws": [], "error": "Content not found"}
            
            # Extract text content
            text_content = content.get_text()
            
            # Split content into sections based on headers
            sections = self._split_into_sections(text_content, state_name)
            
            return {
                "state": state_name,
                "laws": sections,
                "source_url": self.base_url,
                "extracted_at": time.strftime("%Y-%m-%d %H:%M:%S")
            }
            
        except Exception as e:
            return {"state": state_name, "laws": [], "error": str(e)}
    
    def _split_into_sections(self, text: str, state_name: str) -> List[Dict]:
        """Split text into law sections"""
        sections = []
        
        # Common rental law topics
        topics = [
            "rent control", "security deposits", "eviction", "lease terms",
            "tenant rights", "landlord obligations", "repairs", "utilities",
            "late fees", "notice requirements", "discrimination", "habitability"
        ]
        
        # Split text into paragraphs
        paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
        
        current_section = {"topic": "General Information", "content": "", "state": state_name}
        
        for paragraph in paragraphs:
            # Check if paragraph contains any of our topics
            topic_found = None
            for topic in topics:
                if topic.lower() in paragraph.lower():
                    topic_found = topic
                    break
            
            if topic_found and current_section["content"]:
                # Save current section and start new one
                if current_section["content"].strip():
                    sections.append(current_section.copy())
                current_section = {"topic": topic_found.title(), "content": paragraph, "state": state_name}
            else:
                # Add to current section
                if current_section["content"]:
                    current_section["content"] += "\n\n" + paragraph
                else:
                    current_section["content"] = paragraph
        
        # Add the last section
        if current_section["content"].strip():
            sections.append(current_section)
        
        return sections
    
    def collect_all_states(self) -> Dict:
        """Collect rental law data for all three states"""
        states = ["California", "Washington", "Texas"]
        all_data = {}
        
        for state in states:
            print(f"Collecting data for {state}...")
            state_data = self.extract_state_laws(state)
            all_data[state] = state_data
            time.sleep(2)  # Be respectful to the server
        
        return all_data
    
    def save_data(self, data: Dict, filename: str = "rental_laws_data.json"):
        """Save collected data to JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Data saved to {filename}")

def main():
    collector = RentalLawDataCollector()
    
    # Collect data for all states
    all_data = collector.collect_all_states()
    
    # Save to file
    collector.save_data(all_data)
    
    # Print summary
    for state, data in all_data.items():
        print(f"\n{state}:")
        print(f"  Sections found: {len(data.get('laws', []))}")
        if 'error' in data:
            print(f"  Error: {data['error']}")

if __name__ == "__main__":
    main() 
"""
MASTER INTEGRATION SYSTEM
Connects all AI systems, data structures, and features
"""

import sys
import os

# Add paths
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.ml.ultimate_ai_engine import ultimate_ai
from src.ml.advanced_ai_assistant import AdvancedAIAssistant
from src.core.hyper_data_structures import (
    quantum_trie, fractal_tree, hypergraph, temporal_skiplist, multidim_index
)
from src.core.hyper_search_engine import hyper_search
from src.ml.self_research_engine import SelfResearchEngine
from src.core.source_manager import source_manager
from typing import Dict, List, Any
import time


class MasterAISystem:
    """
    MASTER AI SYSTEM - Integrates everything
    """
    
    def __init__(self):
        print("🚀 Initializing Master AI System...")
        
        # Core AI systems
        self.ultimate_ai = ultimate_ai
        self.advanced_assistant = AdvancedAIAssistant()
        
        # Data structures
        self.quantum_trie = quantum_trie
        self.fractal_tree = fractal_tree
        self.hypergraph = hypergraph
        self.temporal_skiplist = temporal_skiplist
        self.multidim_index = multidim_index
        
        # Search and research
        self.hyper_search = hyper_search
        self.self_research = SelfResearchEngine(
            hyper_search,
            self.advanced_assistant.doc_manager,
            self.advanced_assistant.context_memory
        )
        
        # Source management
        self.source_manager = source_manager
        
        # Integration state
        self.active_systems = []
        self.system_stats = {}
        
        self._initialize_systems()
        
        print("✅ Master AI System initialized!")
    
    def _initialize_systems(self):
        """Initialize all subsystems"""
        self.active_systems = [
            'ultimate_ai',
            'advanced_assistant',
            'hyper_search',
            'self_research',
            'quantum_trie',
            'fractal_tree',
            'hypergraph',
            'source_manager'
        ]
        
        for system in self.active_systems:
            self.system_stats[system] = {
                'initialized': True,
                'last_used': time.time(),
                'usage_count': 0
            }
    
    def process_query(self, query: str, context: Dict = None) -> Dict:
        """
        Process query using all integrated systems
        """
        print(f"\n🧠 Processing: {query}")
        
        result = {
            'query': query,
            'timestamp': time.time(),
            'responses': {},
            'sources': [],
            'confidence': 0.0
        }
        
        # 1. Advanced Assistant Response
        print("  → Advanced Assistant...")
        assistant_response = self.advanced_assistant.respond(query)
        result['responses']['assistant'] = assistant_response
        self._update_stats('advanced_assistant')
        
        # 2. Hyper Search
        print("  → Hyper Search...")
        search_results = self.hyper_search.hyper_search(query, max_results=5)
        result['responses']['search'] = search_results
        self._update_stats('hyper_search')
        
        # Track sources
        for sr in search_results:
            source_id = self.source_manager.register_source(
                sr['source'],
                sr['url'],
                {'title': sr['title']}
            )
            result['sources'].append(source_id)
        
        # 3. Store in data structures
        print("  → Storing in data structures...")
        self._store_in_structures(query, result)
        
        # 4. Calculate confidence
        result['confidence'] = self._calculate_confidence(result)
        
        print(f"✅ Processed with {result['confidence']:.0%} confidence")
        
        return result
    
    def analyze_image_ultimate(self, image, x: int, y: int) -> Dict:
        """
        Analyze image using Ultimate AI
        """
        print(f"\n🎨 Analyzing image at ({x}, {y})...")
        
        analysis = self.ultimate_ai.understand_anything(image, x, y)
        self._update_stats('ultimate_ai')
        
        # Track source
        source_id = self.source_manager.register_source(
            'image_analysis',
            f'point_{x}_{y}',
            {'type': 'ultimate_ai'}
        )
        
        return {
            'analysis': analysis,
            'source_id': source_id,
            'timestamp': time.time()
        }
    
    def start_autonomous_learning(self, topics: List[str] = None):
        """
        Start autonomous research and learning
        """
        print("\n🔬 Starting autonomous learning...")
        
        if topics:
            for topic in topics:
                self.self_research.add_research_topic(topic, priority=5)
        
        self.self_research.start_autonomous_research()
        print("✅ Autonomous learning started!")
    
    def stop_autonomous_learning(self):
        """Stop autonomous learning"""
        self.self_research.stop_autonomous_research()
        print("⏸️  Autonomous learning stopped")
    
    def get_knowledge(self, topic: str) -> Dict:
        """
        Get all knowledge about a topic from all systems
        """
        print(f"\n📚 Gathering knowledge about: {topic}")
        
        knowledge = {
            'topic': topic,
            'sources': [],
            'facts': [],
            'related_topics': [],
            'confidence': 0.0
        }
        
        # From context memory
        context = self.advanced_assistant.context_memory.get_relevant_context(
            topic,
            self.advanced_assistant.doc_manager
        )
        if context:
            knowledge['facts'].append({
                'source': 'context_memory',
                'content': context
            })
        
        # From research engine
        research_summary = self.self_research.get_knowledge_summary(topic)
        if research_summary:
            knowledge['facts'].append({
                'source': 'self_research',
                'content': research_summary
            })
        
        # Related topics from semantic graph
        related = self.advanced_assistant.context_memory.get_related_topics(topic)
        knowledge['related_topics'] = related
        
        # Calculate confidence
        knowledge['confidence'] = min(len(knowledge['facts']) / 5, 1.0)
        
        return knowledge
    
    def add_document_integrated(self, file_path: str) -> Dict:
        """
        Add document with full integration
        """
        print(f"\n📄 Adding document: {file_path}")
        
        # Add to assistant
        result = self.advanced_assistant.add_document(file_path)
        
        # Register source
        source_id = self.source_manager.register_source(
            'document',
            file_path,
            {'type': 'file'}
        )
        
        # Store in quantum trie for fast search
        doc_info = self.advanced_assistant.doc_manager.get_document(file_path)
        if doc_info:
            for phrase in doc_info.get('key_phrases', []):
                self.quantum_trie.insert(phrase, file_path)
        
        return {
            'result': result,
            'source_id': source_id,
            'indexed': True
        }
    
    def search_everything(self, query: str) -> Dict:
        """
        Search across all systems
        """
        print(f"\n🔍 Searching everything for: {query}")
        
        results = {
            'query': query,
            'web_results': [],
            'document_results': [],
            'quantum_results': [],
            'knowledge_results': {},
            'total_results': 0
        }
        
        # Web search
        web = self.hyper_search.hyper_search(query, max_results=10)
        results['web_results'] = web
        
        # Document search
        docs = self.advanced_assistant.doc_manager.search_documents(query)
        results['document_results'] = docs
        
        # Quantum trie search
        quantum = self.quantum_trie.quantum_search(query)
        results['quantum_results'] = quantum
        
        # Knowledge base
        knowledge = self.get_knowledge(query)
        results['knowledge_results'] = knowledge
        
        results['total_results'] = (
            len(web) + len(docs) + len(quantum) + len(knowledge.get('facts', []))
        )
        
        print(f"✅ Found {results['total_results']} total results")
        
        return results
    
    def get_system_status(self) -> Dict:
        """
        Get status of all systems
        """
        return {
            'active_systems': self.active_systems,
            'system_stats': self.system_stats,
            'research_status': self.self_research.get_research_status(),
            'source_count': len(self.source_manager.sources),
            'data_count': len(self.source_manager.data_sources),
            'quantum_trie_size': self.quantum_trie.size,
            'fractal_tree_size': self.fractal_tree.size,
            'hypergraph_nodes': len(self.hypergraph.nodes),
            'timestamp': time.time()
        }
    
    def _store_in_structures(self, query: str, result: Dict):
        """Store data in advanced data structures"""
        # Quantum trie
        self.quantum_trie.insert(query, result)
        
        # Multidimensional index
        self.multidim_index.insert({
            'type': 'query',
            'category': 'search',
            'priority': result['confidence'],
            'data': result
        })
        
        # Temporal skip list
        self.temporal_skiplist.insert(query, result)
        
        # Hypergraph - connect query to sources
        self.hypergraph.add_node(query, {'type': 'query', 'timestamp': time.time()})
        for source_id in result.get('sources', []):
            self.hypergraph.add_node(source_id, {'type': 'source'})
            self.hypergraph.add_hyperedge([query, source_id])
    
    def _calculate_confidence(self, result: Dict) -> float:
        """Calculate confidence score"""
        factors = []
        
        # Number of sources
        if result.get('sources'):
            factors.append(min(len(result['sources']) / 5, 1.0))
        
        # Search results quality
        search_results = result['responses'].get('search', [])
        if search_results:
            avg_score = sum(r.get('score', 0) for r in search_results) / len(search_results)
            factors.append(avg_score)
        
        # Assistant response length (proxy for quality)
        assistant_resp = result['responses'].get('assistant', '')
        if assistant_resp:
            factors.append(min(len(assistant_resp) / 500, 1.0))
        
        return sum(factors) / len(factors) if factors else 0.5
    
    def _update_stats(self, system: str):
        """Update system usage statistics"""
        if system in self.system_stats:
            self.system_stats[system]['last_used'] = time.time()
            self.system_stats[system]['usage_count'] += 1


# Global instance
master_system = MasterAISystem()


def demo():
    """Demo of master system"""
    print("\n" + "="*60)
    print("🚀 MASTER AI SYSTEM DEMO")
    print("="*60)
    
    # Test query processing
    result = master_system.process_query("What is machine learning?")
    print(f"\nQuery result: {result['confidence']:.0%} confidence")
    print(f"Sources: {len(result['sources'])}")
    
    # Test search
    search_result = master_system.search_everything("Python programming")
    print(f"\nSearch found {search_result['total_results']} results")
    
    # System status
    status = master_system.get_system_status()
    print(f"\nSystem status:")
    print(f"  Active systems: {len(status['active_systems'])}")
    print(f"  Sources tracked: {status['source_count']}")
    print(f"  Quantum trie size: {status['quantum_trie_size']}")
    
    print("\n" + "="*60)
    print("✅ DEMO COMPLETE!")
    print("="*60)


if __name__ == '__main__':
    demo()

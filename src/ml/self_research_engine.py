"""
SELF-RESEARCH ENGINE
AI that researches topics autonomously and learns continuously
"""

import time
import threading
from typing import Dict, List, Any
from collections import defaultdict
import json
import os


class SelfResearchEngine:
    """AI that researches and learns autonomously"""
    
    def __init__(self, search_engine, doc_manager, context_memory):
        self.search_engine = search_engine
        self.doc_manager = doc_manager
        self.context_memory = context_memory
        
        self.research_queue = []
        self.research_history = []
        self.knowledge_graph = defaultdict(dict)
        self.learning_goals = []
        self.is_researching = False
        self.research_thread = None
    
    def add_research_topic(self, topic: str, priority: int = 5):
        """Add topic to research queue"""
        self.research_queue.append({
            'topic': topic,
            'priority': priority,
            'added_time': time.time(),
            'status': 'pending'
        })
        self.research_queue.sort(key=lambda x: x['priority'], reverse=True)
    
    def start_autonomous_research(self):
        """Start autonomous research in background"""
        if not self.is_researching:
            self.is_researching = True
            self.research_thread = threading.Thread(target=self._research_loop, daemon=True)
            self.research_thread.start()
    
    def stop_autonomous_research(self):
        """Stop autonomous research"""
        self.is_researching = False
        if self.research_thread:
            self.research_thread.join(timeout=5)
    
    def _research_loop(self):
        """Main research loop"""
        while self.is_researching:
            if self.research_queue:
                topic_item = self.research_queue.pop(0)
                self._research_topic(topic_item)
            else:
                # Auto-generate research topics from knowledge gaps
                self._identify_knowledge_gaps()
            
            time.sleep(10)  # Research every 10 seconds
    
    def _research_topic(self, topic_item: Dict):
        """Research a specific topic"""
        topic = topic_item['topic']
        print(f"🔬 Researching: {topic}")
        
        try:
            # Search multiple sources
            results = self.search_engine.hyper_search(
                topic,
                sources=['wikipedia', 'github', 'stackoverflow', 'arxiv'],
                max_results=10
            )
            
            # Process results
            learned_facts = []
            for result in results[:5]:  # Top 5 results
                # Extract key information
                fact = {
                    'topic': topic,
                    'source': result['source'],
                    'title': result['title'],
                    'content': result['snippet'],
                    'url': result['url'],
                    'timestamp': time.time()
                }
                learned_facts.append(fact)
                
                # Store in context memory
                self.context_memory.store_context(
                    topic,
                    result['snippet'],
                    result['url']
                )
                
                # Add to knowledge graph
                self.knowledge_graph[topic][result['title']] = {
                    'content': result['snippet'],
                    'source': result['source'],
                    'url': result['url']
                }
            
            # Record research
            self.research_history.append({
                'topic': topic,
                'facts_learned': len(learned_facts),
                'sources': list(set(r['source'] for r in results)),
                'timestamp': time.time(),
                'status': 'completed'
            })
            
            # Identify related topics
            related_topics = self._extract_related_topics(learned_facts)
            for related in related_topics[:3]:  # Add top 3 related topics
                if not any(t['topic'] == related for t in self.research_queue):
                    self.add_research_topic(related, priority=3)
            
            print(f"✅ Learned {len(learned_facts)} facts about {topic}")
            
        except Exception as e:
            print(f"❌ Research error for {topic}: {e}")
            self.research_history.append({
                'topic': topic,
                'error': str(e),
                'timestamp': time.time(),
                'status': 'failed'
            })
    
    def _identify_knowledge_gaps(self):
        """Identify gaps in knowledge and add to research queue"""
        # Analyze context memory for incomplete topics
        topics = list(self.context_memory.semantic_graph.nodes.keys())
        
        for topic in topics[:5]:  # Check first 5 topics
            # Check if topic needs more research
            related = self.context_memory.semantic_graph.find_related(topic, depth=1)
            
            if len(related) < 3:  # Few connections = knowledge gap
                self.add_research_topic(topic, priority=2)
    
    def _extract_related_topics(self, facts: List[Dict]) -> List[str]:
        """Extract related topics from learned facts"""
        import re
        
        related = set()
        for fact in facts:
            # Extract capitalized words (potential topics)
            words = re.findall(r'\b[A-Z][a-z]+\b', fact['content'])
            related.update(words[:5])  # Top 5 words per fact
        
        return list(related)
    
    def get_research_status(self) -> Dict:
        """Get current research status"""
        return {
            'is_researching': self.is_researching,
            'queue_size': len(self.research_queue),
            'total_researched': len(self.research_history),
            'knowledge_topics': len(self.knowledge_graph),
            'recent_topics': [h['topic'] for h in self.research_history[-5:]],
            'pending_topics': [q['topic'] for q in self.research_queue[:5]]
        }
    
    def get_knowledge_summary(self, topic: str) -> str:
        """Get summary of learned knowledge about topic"""
        if topic in self.knowledge_graph:
            facts = self.knowledge_graph[topic]
            summary = f"# Knowledge about {topic}\n\n"
            
            for title, info in list(facts.items())[:5]:
                summary += f"## {title}\n"
                summary += f"Source: {info['source']}\n"
                summary += f"{info['content'][:200]}...\n\n"
            
            return summary
        else:
            return f"No knowledge about {topic} yet. Adding to research queue..."
    
    def save_knowledge(self, filepath: str = 'knowledge_base.json'):
        """Save learned knowledge to file"""
        data = {
            'knowledge_graph': dict(self.knowledge_graph),
            'research_history': self.research_history,
            'timestamp': time.time()
        }
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_knowledge(self, filepath: str = 'knowledge_base.json'):
        """Load knowledge from file"""
        if os.path.exists(filepath):
            with open(filepath, 'r') as f:
                data = json.load(f)
                self.knowledge_graph = defaultdict(dict, data.get('knowledge_graph', {}))
                self.research_history = data.get('research_history', [])


if __name__ == '__main__':
    print("🧠 Self-Research Engine initialized")
    print("Can autonomously research and learn any topic!")

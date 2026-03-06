"""
SOURCE MANAGEMENT SYSTEM
Track origins, sources, and provenance of all data
"""

import time
import hashlib
from typing import Dict, List, Any, Optional
from collections import defaultdict
import json


class SourceManager:
    """Manages sources and origins of all data"""
    
    def __init__(self):
        self.sources = {}  # source_id -> source_info
        self.data_sources = {}  # data_id -> source_id
        self.source_graph = defaultdict(set)  # source relationships
        self.provenance_chain = defaultdict(list)  # data -> chain of sources
        self.source_stats = defaultdict(lambda: {
            'items': 0,
            'reliability': 1.0,
            'last_used': 0
        })
    
    def register_source(self, source_type: str, source_url: str, 
                       metadata: Dict = None) -> str:
        """Register a new source"""
        source_id = self._generate_source_id(source_type, source_url)
        
        if source_id not in self.sources:
            self.sources[source_id] = {
                'id': source_id,
                'type': source_type,
                'url': source_url,
                'metadata': metadata or {},
                'registered_time': time.time(),
                'reliability_score': 1.0
            }
        
        return source_id
    
    def track_data(self, data_id: str, source_id: str, 
                   parent_data_id: Optional[str] = None):
        """Track data origin"""
        self.data_sources[data_id] = source_id
        self.source_stats[source_id]['items'] += 1
        self.source_stats[source_id]['last_used'] = time.time()
        
        # Build provenance chain
        if parent_data_id and parent_data_id in self.provenance_chain:
            self.provenance_chain[data_id] = self.provenance_chain[parent_data_id] + [source_id]
        else:
            self.provenance_chain[data_id] = [source_id]
    
    def get_source(self, source_id: str) -> Optional[Dict]:
        """Get source information"""
        return self.sources.get(source_id)
    
    def get_data_source(self, data_id: str) -> Optional[str]:
        """Get source of data"""
        return self.data_sources.get(data_id)
    
    def get_provenance(self, data_id: str) -> List[Dict]:
        """Get full provenance chain"""
        chain = self.provenance_chain.get(data_id, [])
        return [self.sources.get(sid) for sid in chain if sid in self.sources]
    
    def add_source_relationship(self, source_id1: str, source_id2: str):
        """Add relationship between sources"""
        self.source_graph[source_id1].add(source_id2)
        self.source_graph[source_id2].add(source_id1)
    
    def get_related_sources(self, source_id: str) -> List[str]:
        """Get related sources"""
        return list(self.source_graph.get(source_id, set()))
    
    def update_reliability(self, source_id: str, score: float):
        """Update source reliability score"""
        if source_id in self.sources:
            self.sources[source_id]['reliability_score'] = score
            self.source_stats[source_id]['reliability'] = score
    
    def get_top_sources(self, n: int = 10) -> List[Dict]:
        """Get top sources by usage and reliability"""
        scored_sources = []
        
        for source_id, stats in self.source_stats.items():
            if source_id in self.sources:
                score = stats['items'] * stats['reliability']
                scored_sources.append({
                    'source': self.sources[source_id],
                    'stats': stats,
                    'score': score
                })
        
        scored_sources.sort(key=lambda x: x['score'], reverse=True)
        return scored_sources[:n]
    
    def get_source_stats(self, source_id: str) -> Dict:
        """Get statistics for source"""
        return self.source_stats.get(source_id, {})
    
    def verify_data_origin(self, data_id: str) -> Dict:
        """Verify and return data origin information"""
        source_id = self.get_data_source(data_id)
        
        if not source_id:
            return {'verified': False, 'reason': 'No source found'}
        
        source = self.get_source(source_id)
        provenance = self.get_provenance(data_id)
        
        return {
            'verified': True,
            'source': source,
            'provenance_chain': provenance,
            'chain_length': len(provenance),
            'reliability': source.get('reliability_score', 0) if source else 0
        }
    
    def export_sources(self) -> Dict:
        """Export all source information"""
        return {
            'sources': self.sources,
            'data_sources': self.data_sources,
            'source_graph': {k: list(v) for k, v in self.source_graph.items()},
            'provenance_chain': self.provenance_chain,
            'source_stats': dict(self.source_stats),
            'timestamp': time.time()
        }
    
    def import_sources(self, data: Dict):
        """Import source information"""
        self.sources = data.get('sources', {})
        self.data_sources = data.get('data_sources', {})
        self.source_graph = defaultdict(set, {
            k: set(v) for k, v in data.get('source_graph', {}).items()
        })
        self.provenance_chain = defaultdict(list, data.get('provenance_chain', {}))
        self.source_stats = defaultdict(lambda: {
            'items': 0,
            'reliability': 1.0,
            'last_used': 0
        }, data.get('source_stats', {}))
    
    def _generate_source_id(self, source_type: str, source_url: str) -> str:
        """Generate unique source ID"""
        key = f"{source_type}:{source_url}"
        return hashlib.md5(key.encode()).hexdigest()[:16]


# Global instance
source_manager = SourceManager()


if __name__ == '__main__':
    print("📋 Source Manager initialized")
    print("Tracking all data origins and provenance")

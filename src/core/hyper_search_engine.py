"""
HYPER SEARCH ENGINE
Multi-source scraping, filtering, sorting, scoring with advanced algorithms
"""

import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Any, Optional
import re
import json
import time
from urllib.parse import urljoin, urlparse, quote_plus
from collections import defaultdict
import threading
from queue import Queue
import hashlib


class HyperSearchEngine:
    """Advanced multi-source search with intelligent filtering and scoring"""
    
    def __init__(self):
        self.search_sources = {
            'wikipedia': self._search_wikipedia,
            'github': self._search_github,
            'stackoverflow': self._search_stackoverflow,
            'arxiv': self._search_arxiv,
            'general': self._search_general
        }
        self.cache = {}
        self.results_db = defaultdict(list)
        self.scoring_weights = {
            'relevance': 0.4,
            'freshness': 0.2,
            'authority': 0.2,
            'completeness': 0.2
        }
    
    def hyper_search(self, query: str, sources: List[str] = None, 
                     max_results: int = 50) -> List[Dict]:
        """
        Perform hyper search across multiple sources simultaneously
        """
        if sources is None:
            sources = list(self.search_sources.keys())
        
        # Check cache
        cache_key = self._get_cache_key(query, sources)
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        # Parallel search across sources
        results_queue = Queue()
        threads = []
        
        for source in sources:
            if source in self.search_sources:
                thread = threading.Thread(
                    target=self._search_source_threaded,
                    args=(source, query, results_queue)
                )
                thread.start()
                threads.append(thread)
        
        # Wait for all threads
        for thread in threads:
            thread.join(timeout=10)
        
        # Collect results
        all_results = []
        while not results_queue.empty():
            all_results.extend(results_queue.get())
        
        # Filter, score, and sort
        filtered = self.filter_results(all_results, query)
        scored = self.score_results(filtered, query)
        sorted_results = self.sort_results(scored)[:max_results]
        
        # Cache results
        self.cache[cache_key] = sorted_results
        
        return sorted_results
    
    def _search_source_threaded(self, source: str, query: str, queue: Queue):
        """Thread-safe search wrapper"""
        try:
            results = self.search_sources[source](query)
            queue.put(results)
        except Exception as e:
            print(f"Error searching {source}: {e}")
            queue.put([])
    
    def _search_wikipedia(self, query: str) -> List[Dict]:
        """Search Wikipedia"""
        try:
            url = f"https://en.wikipedia.org/w/api.php"
            params = {
                'action': 'query',
                'list': 'search',
                'srsearch': query,
                'format': 'json',
                'srlimit': 10
            }
            
            response = requests.get(url, params=params, timeout=5)
            data = response.json()
            
            results = []
            for item in data.get('query', {}).get('search', []):
                results.append({
                    'title': item['title'],
                    'snippet': item['snippet'],
                    'url': f"https://en.wikipedia.org/wiki/{item['title'].replace(' ', '_')}",
                    'source': 'wikipedia',
                    'timestamp': time.time(),
                    'authority': 0.9  # Wikipedia is authoritative
                })
            
            return results
        except Exception as e:
            print(f"Wikipedia search error: {e}")
            return []
    
    def _search_github(self, query: str) -> List[Dict]:
        """Search GitHub repositories"""
        try:
            url = f"https://api.github.com/search/repositories"
            params = {
                'q': query,
                'sort': 'stars',
                'order': 'desc',
                'per_page': 10
            }
            
            response = requests.get(url, params=params, timeout=5)
            data = response.json()
            
            results = []
            for item in data.get('items', []):
                results.append({
                    'title': item['full_name'],
                    'snippet': item.get('description', 'No description'),
                    'url': item['html_url'],
                    'source': 'github',
                    'timestamp': time.time(),
                    'authority': min(item['stargazers_count'] / 1000, 1.0),
                    'metadata': {
                        'stars': item['stargazers_count'],
                        'language': item.get('language', 'Unknown')
                    }
                })
            
            return results
        except Exception as e:
            print(f"GitHub search error: {e}")
            return []
    
    def _search_stackoverflow(self, query: str) -> List[Dict]:
        """Search Stack Overflow"""
        try:
            url = f"https://api.stackexchange.com/2.3/search"
            params = {
                'order': 'desc',
                'sort': 'relevance',
                'intitle': query,
                'site': 'stackoverflow'
            }
            
            response = requests.get(url, params=params, timeout=5)
            data = response.json()
            
            results = []
            for item in data.get('items', []):
                results.append({
                    'title': item['title'],
                    'snippet': f"Score: {item.get('score', 0)}, Answers: {item.get('answer_count', 0)}",
                    'url': item['link'],
                    'source': 'stackoverflow',
                    'timestamp': time.time(),
                    'authority': min(item.get('score', 0) / 100, 1.0),
                    'metadata': {
                        'score': item.get('score', 0),
                        'answers': item.get('answer_count', 0),
                        'views': item.get('view_count', 0)
                    }
                })
            
            return results
        except Exception as e:
            print(f"StackOverflow search error: {e}")
            return []
    
    def _search_arxiv(self, query: str) -> List[Dict]:
        """Search arXiv papers"""
        try:
            url = f"http://export.arxiv.org/api/query"
            params = {
                'search_query': f'all:{query}',
                'start': 0,
                'max_results': 10
            }
            
            response = requests.get(url, params=params, timeout=5)
            
            # Parse XML response
            from xml.etree import ElementTree as ET
            root = ET.fromstring(response.content)
            
            results = []
            for entry in root.findall('{http://www.w3.org/2005/Atom}entry'):
                title = entry.find('{http://www.w3.org/2005/Atom}title').text
                summary = entry.find('{http://www.w3.org/2005/Atom}summary').text
                link = entry.find('{http://www.w3.org/2005/Atom}id').text
                
                results.append({
                    'title': title.strip(),
                    'snippet': summary.strip()[:200],
                    'url': link,
                    'source': 'arxiv',
                    'timestamp': time.time(),
                    'authority': 0.85  # Academic papers are authoritative
                })
            
            return results
        except Exception as e:
            print(f"arXiv search error: {e}")
            return []
    
    def _search_general(self, query: str) -> List[Dict]:
        """General web search using DuckDuckGo HTML"""
        try:
            url = f"https://html.duckduckgo.com/html/"
            data = {'q': query}
            headers = {'User-Agent': 'Mozilla/5.0'}
            
            response = requests.post(url, data=data, headers=headers, timeout=5)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            results = []
            for result in soup.find_all('div', class_='result')[:10]:
                title_elem = result.find('a', class_='result__a')
                snippet_elem = result.find('a', class_='result__snippet')
                
                if title_elem and snippet_elem:
                    results.append({
                        'title': title_elem.text.strip(),
                        'snippet': snippet_elem.text.strip(),
                        'url': title_elem.get('href', ''),
                        'source': 'general',
                        'timestamp': time.time(),
                        'authority': 0.5  # General web results
                    })
            
            return results
        except Exception as e:
            print(f"General search error: {e}")
            return []
    
    def filter_results(self, results: List[Dict], query: str) -> List[Dict]:
        """Advanced filtering of results"""
        filtered = []
        seen_urls = set()
        query_words = set(query.lower().split())
        
        for result in results:
            # Remove duplicates
            if result['url'] in seen_urls:
                continue
            seen_urls.add(result['url'])
            
            # Filter by relevance
            title_words = set(result['title'].lower().split())
            snippet_words = set(result['snippet'].lower().split())
            
            # Must have at least one query word
            if query_words & (title_words | snippet_words):
                filtered.append(result)
        
        return filtered
    
    def score_results(self, results: List[Dict], query: str) -> List[Dict]:
        """Score results using multiple factors"""
        query_words = set(query.lower().split())
        current_time = time.time()
        
        for result in results:
            # Relevance score
            title_words = set(result['title'].lower().split())
            snippet_words = set(result['snippet'].lower().split())
            
            title_matches = len(query_words & title_words)
            snippet_matches = len(query_words & snippet_words)
            
            relevance = (title_matches * 2 + snippet_matches) / (len(query_words) * 3)
            
            # Freshness score (decay over time)
            age_hours = (current_time - result.get('timestamp', current_time)) / 3600
            freshness = 1.0 / (1.0 + age_hours / 24)  # Decay over days
            
            # Authority score (from source)
            authority = result.get('authority', 0.5)
            
            # Completeness score
            completeness = min(len(result['snippet']) / 200, 1.0)
            
            # Combined score
            score = (
                self.scoring_weights['relevance'] * relevance +
                self.scoring_weights['freshness'] * freshness +
                self.scoring_weights['authority'] * authority +
                self.scoring_weights['completeness'] * completeness
            )
            
            result['score'] = score
            result['score_breakdown'] = {
                'relevance': relevance,
                'freshness': freshness,
                'authority': authority,
                'completeness': completeness
            }
        
        return results
    
    def sort_results(self, results: List[Dict]) -> List[Dict]:
        """Sort results by score"""
        return sorted(results, key=lambda x: x.get('score', 0), reverse=True)
    
    def _get_cache_key(self, query: str, sources: List[str]) -> str:
        """Generate cache key"""
        key_str = f"{query}_{','.join(sorted(sources))}"
        return hashlib.md5(key_str.encode()).hexdigest()
    
    def scrape_url(self, url: str) -> Dict:
        """Scrape content from URL"""
        try:
            response = requests.get(url, timeout=10, headers={
                'User-Agent': 'Mozilla/5.0'
            })
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract text
            for script in soup(["script", "style"]):
                script.decompose()
            
            text = soup.get_text()
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = '\n'.join(chunk for chunk in chunks if chunk)
            
            # Extract metadata
            title = soup.title.string if soup.title else ''
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            description = meta_desc['content'] if meta_desc else ''
            
            # Extract links
            links = [urljoin(url, a.get('href', '')) for a in soup.find_all('a', href=True)]
            
            # Extract images
            images = [urljoin(url, img.get('src', '')) for img in soup.find_all('img', src=True)]
            
            return {
                'url': url,
                'title': title,
                'description': description,
                'text': text[:5000],  # First 5000 chars
                'links': links[:50],  # First 50 links
                'images': images[:20],  # First 20 images
                'timestamp': time.time()
            }
        except Exception as e:
            return {'error': str(e), 'url': url}
    
    def deep_scrape(self, start_url: str, max_depth: int = 2, max_pages: int = 50) -> List[Dict]:
        """Deep scraping with link following"""
        visited = set()
        to_visit = [(start_url, 0)]
        results = []
        
        while to_visit and len(results) < max_pages:
            url, depth = to_visit.pop(0)
            
            if url in visited or depth > max_depth:
                continue
            
            visited.add(url)
            
            # Scrape page
            scraped = self.scrape_url(url)
            if 'error' not in scraped:
                results.append(scraped)
                
                # Add links to visit
                if depth < max_depth:
                    for link in scraped.get('links', [])[:10]:
                        if link not in visited:
                            to_visit.append((link, depth + 1))
            
            time.sleep(0.5)  # Be polite
        
        return results


# Global instance
hyper_search = HyperSearchEngine()


if __name__ == '__main__':
    print("🔍 Hyper Search Engine initialized")
    print("Sources: Wikipedia, GitHub, StackOverflow, arXiv, General Web")

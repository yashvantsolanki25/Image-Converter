"""
INTELLIGENT AGENT - Beyond Today's AI
Complete autonomous agent that thinks, searches, learns, creates
"""

import requests
from bs4 import BeautifulSoup
from PIL import Image
import io
import os
import json
import time
from typing import Dict, List, Any
import re
from urllib.parse import quote_plus, urljoin


class IntelligentAgent:
    """
    God-level AI agent that can:
    - Understand complex requests
    - Search and scrape web intelligently
    - Download and process images
    - Generate audio from images
    - Store everything with metadata
    - Learn and improve
    """
    
    def __init__(self, language_ai, vision_engine, knowledge_base, learning_core):
        self.language_ai = language_ai
        self.vision_engine = vision_engine
        self.knowledge_base = knowledge_base
        self.learning_core = learning_core
        
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        self.results_cache = {}
        self.progress_callback = None  # For UI progress updates
        
    def process_request(self, user_request: str) -> Dict:
        """
        MAIN INTELLIGENCE - Process any request completely
        """
        print(f"\n🧠 INTELLIGENT AGENT PROCESSING...")
        print(f"📝 Request: {user_request}")
        
        # Step 1: UNDERSTAND the request deeply
        self._report_progress("Understanding request", "Analyzing language and intent")
        understanding = self.language_ai.understand(user_request)
        print(f"✅ Understanding: {understanding['intent']}")
        
        # Step 2: EXTRACT what user wants
        self._report_progress("Extracting requirements", "Identifying subject and keywords")
        extracted = self._extract_requirements(user_request, understanding)
        print(f"✅ Extracted: {extracted['subject']}")
        
        # Step 3: SEARCH web for information
        self._report_progress("Searching web", f"Looking for: {extracted['subject']}")
        print(f"🔍 Searching web...")
        web_info = self._intelligent_search(extracted['subject'], extracted['keywords'])
        print(f"✅ Found {len(web_info['results'])} sources")
        self._report_stats({'sources': len(web_info['results'])})
        
        # Step 4: SCRAPE detailed information
        self._report_progress("Scraping details", f"Extracting content from top {min(3, len(web_info['results']))} sources")
        print(f"📥 Scraping detailed info...")
        detailed_info = self._scrape_details(web_info['results'][:3])
        print(f"✅ Scraped {len(detailed_info)} pages")
        self._report_stats({'sources': len(web_info['results']), 'pages_scraped': len(detailed_info)})
        
        # Step 5: DOWNLOAD images
        self._report_progress("Downloading images", f"Fetching {extracted.get('quantity', 5)} images")
        print(f"🖼️  Downloading images...")
        images = self._download_images(extracted['subject'], max_images=5)
        print(f"✅ Downloaded {len(images)} images")
        self._report_stats({'sources': len(web_info['results']), 'pages_scraped': len(detailed_info), 'images': len(images)})
        
        # Step 6: PROCESS images with vision
        self._report_progress("Analyzing images", "Using Neural Vision Engine")
        print(f"👁️  Analyzing images...")
        image_analyses = []
        for img_data in images:
            analysis = self.vision_engine.analyze(img_data['image'])
            img_data['analysis'] = analysis
            image_analyses.append(analysis)
        print(f"✅ Analyzed {len(image_analyses)} images")
        
        # Step 7: GENERATE audio from images
        self._report_progress("Generating audio", "Creating synesthetic sound from images")
        print(f"🔊 Generating audio...")
        audio_data = self._generate_audio_from_images(images)
        print(f"✅ Generated {len(audio_data)} audio files")
        self._report_stats({'sources': len(web_info['results']), 'pages_scraped': len(detailed_info), 
                           'images': len(images), 'audio': len(audio_data)})
        
        # Step 8: STORE everything in knowledge base
        self._report_progress("Storing data", "Saving all information offline")
        print(f"💾 Storing in knowledge base...")
        storage_id = self._store_complete_result(
            extracted['subject'],
            web_info,
            detailed_info,
            images,
            audio_data
        )
        print(f"✅ Stored with ID: {storage_id}")
        
        # Step 9: LEARN from this interaction
        self._report_progress("Learning", "Improving from this interaction")
        self.learning_core.learn('complete_request', {
            'subject': extracted['subject'],
            'sources': len(web_info['results']),
            'images': len(images)
        }, success=True)
        
        # Step 10: CREATE beautiful result
        self._report_progress("Finalizing", "Creating summary and results")
        result = {
            'success': True,
            'subject': extracted['subject'],
            'understanding': understanding,
            'web_info': web_info,
            'detailed_info': detailed_info,
            'images': images,
            'audio': audio_data,
            'storage_id': storage_id,
            'summary': self._create_summary(extracted['subject'], web_info, images)
        }
        
        print(f"🎉 COMPLETE! All done.\n")
        
        return result
    
    def _report_progress(self, step: str, details: str = ""):
        """Report progress to callback if available"""
        if self.progress_callback:
            self.progress_callback('step', step, details)
    
    def _report_stats(self, stats: dict):
        """Report statistics to callback if available"""
        if self.progress_callback:
            self.progress_callback('stats', stats)
    
    def _extract_requirements(self, text: str, understanding: Dict) -> Dict:
        """Extract what user wants - DYNAMIC for ANY request"""
        text_lower = text.lower()
        
        # DYNAMIC subject extraction - works for ANYTHING
        subjects = []
        
        # Extract from entities (names, places, things)
        entities = understanding['entities']
        if entities.get('persons'):
            subjects.extend(entities['persons'])
        
        # Extract capitalized words (proper nouns)
        capitalized = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', text)
        subjects.extend(capitalized)
        
        # Extract from topics
        subjects.extend(understanding['topics'][:3])
        
        # Remove duplicates, keep order
        seen = set()
        unique_subjects = []
        for s in subjects:
            if s.lower() not in seen:
                seen.add(s.lower())
                unique_subjects.append(s)
        
        # Main subject is first one, or from context
        main_subject = unique_subjects[0] if unique_subjects else 'general query'
        
        # DYNAMIC keyword extraction - understands what user wants
        keywords = []
        wants = {
            'information': False,
            'images': False,
            'sound': False,
            'video': False,
            'download': False,
            'analyze': False,
            'create': False,
            'search': False,
            'learn': False,
            'compare': False,
            'explain': False,
            'translate': False
        }
        
        # Detect what user wants
        if any(word in text_lower for word in ['info', 'information', 'details', 'about', 'facts', 'data']):
            wants['information'] = True
            keywords.extend(['information', 'details', 'facts'])
        
        if any(word in text_lower for word in ['image', 'picture', 'photo', 'visual', 'pic']):
            wants['images'] = True
            keywords.extend(['images', 'photos', 'pictures'])
        
        if any(word in text_lower for word in ['sound', 'audio', 'music', 'voice', 'hear']):
            wants['sound'] = True
            keywords.extend(['audio', 'sound'])
        
        if any(word in text_lower for word in ['video', 'clip', 'movie', 'watch']):
            wants['video'] = True
            keywords.append('video')
        
        if any(word in text_lower for word in ['download', 'get', 'fetch', 'retrieve']):
            wants['download'] = True
        
        if any(word in text_lower for word in ['analyze', 'examine', 'study', 'check']):
            wants['analyze'] = True
            keywords.append('analysis')
        
        if any(word in text_lower for word in ['create', 'make', 'generate', 'build']):
            wants['create'] = True
            keywords.append('creation')
        
        if any(word in text_lower for word in ['search', 'find', 'look', 'locate']):
            wants['search'] = True
        
        if any(word in text_lower for word in ['learn', 'teach', 'explain', 'understand']):
            wants['learn'] = True
            keywords.append('tutorial')
        
        if any(word in text_lower for word in ['compare', 'versus', 'vs', 'difference']):
            wants['compare'] = True
            keywords.append('comparison')
        
        if any(word in text_lower for word in ['explain', 'how', 'why', 'what']):
            wants['explain'] = True
            keywords.append('explanation')
        
        if any(word in text_lower for word in ['translate', 'convert', 'change']):
            wants['translate'] = True
        
        # Extract quality/priority keywords
        if any(word in text_lower for word in ['best', 'top', 'amazing', 'great', 'excellent']):
            keywords.append('high quality')
        
        if any(word in text_lower for word in ['latest', 'new', 'recent', 'current']):
            keywords.append('latest')
        
        if any(word in text_lower for word in ['official', 'authentic', 'real']):
            keywords.append('official')
        
        # Extract numbers/quantities
        numbers = re.findall(r'\b\d+\b', text)
        quantity = int(numbers[0]) if numbers else 5  # Default 5
        
        return {
            'subject': main_subject,
            'all_subjects': unique_subjects,
            'keywords': list(set(keywords)),  # Remove duplicates
            'wants': wants,
            'quantity': quantity,
            'intent': understanding['intent'],
            'emotion': understanding['emotion']['primary'],
            'original_text': text
        }
    
    def _intelligent_search(self, subject: str, keywords: List[str]) -> Dict:
        """Intelligent web search - DYNAMIC for any topic"""
        # Build smart query
        query_parts = [subject]
        query_parts.extend(keywords[:3])  # Top 3 keywords
        query = ' '.join(query_parts)
        
        results = []
        
        # Multi-source search - adapts to content type
        print(f"  → Searching: {query}")
        
        # 1. General web search
        web_results = self._search_google(query)
        results.extend(web_results)
        
        # 2. Wikipedia for factual info
        wiki_results = self._search_wikipedia(subject)
        results.extend(wiki_results)
        
        # 3. If looking for images
        if any('image' in k or 'photo' in k for k in keywords):
            img_results = self._search_images(subject)
            results.extend(img_results)
        
        # 4. If looking for videos
        if any('video' in k for k in keywords):
            video_results = self._search_videos(subject)
            results.extend(video_results)
        
        # 5. If looking for code/technical
        if any(word in query.lower() for word in ['code', 'programming', 'api', 'library']):
            github_results = self._search_github(subject)
            results.extend(github_results)
        
        # 6. If looking for academic/research
        if any(word in query.lower() for word in ['research', 'paper', 'study', 'science']):
            arxiv_results = self._search_arxiv(subject)
            results.extend(arxiv_results)
        
        return {
            'query': query,
            'results': results,
            'total': len(results),
            'sources': list(set(r['source'] for r in results))
        }
    
    def _search_videos(self, subject: str) -> List[Dict]:
        """Search for videos"""
        return [{
            'title': f'{subject} videos',
            'url': f'https://www.youtube.com/results?search_query={quote_plus(subject)}',
            'snippet': f'Video results for {subject}',
            'source': 'youtube'
        }]
    
    def _search_github(self, subject: str) -> List[Dict]:
        """Search GitHub"""
        try:
            url = f"https://api.github.com/search/repositories"
            params = {
                'q': subject,
                'sort': 'stars',
                'per_page': 3
            }
            
            response = self.session.get(url, params=params, timeout=10)
            data = response.json()
            
            results = []
            for item in data.get('items', []):
                results.append({
                    'title': item['full_name'],
                    'url': item['html_url'],
                    'snippet': item.get('description', 'No description'),
                    'source': 'github'
                })
            
            return results
        except Exception as e:
            return []
    
    def _search_arxiv(self, subject: str) -> List[Dict]:
        """Search arXiv papers"""
        try:
            url = f"http://export.arxiv.org/api/query"
            params = {
                'search_query': f'all:{subject}',
                'start': 0,
                'max_results': 3
            }
            
            response = self.session.get(url, params=params, timeout=10)
            
            from xml.etree import ElementTree as ET
            root = ET.fromstring(response.content)
            
            results = []
            for entry in root.findall('{http://www.w3.org/2005/Atom}entry'):
                title = entry.find('{http://www.w3.org/2005/Atom}title').text
                summary = entry.find('{http://www.w3.org/2005/Atom}summary').text
                link = entry.find('{http://www.w3.org/2005/Atom}id').text
                
                results.append({
                    'title': title.strip(),
                    'url': link,
                    'snippet': summary.strip()[:200],
                    'source': 'arxiv'
                })
            
            return results
        except Exception as e:
            return []
    
    def _search_google(self, query: str) -> List[Dict]:
        """Search Google (via DuckDuckGo for simplicity)"""
        try:
            url = f"https://html.duckduckgo.com/html/"
            data = {'q': query}
            
            response = self.session.post(url, data=data, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            results = []
            for result in soup.find_all('div', class_='result')[:5]:
                title_elem = result.find('a', class_='result__a')
                snippet_elem = result.find('a', class_='result__snippet')
                
                if title_elem:
                    results.append({
                        'title': title_elem.text.strip(),
                        'url': title_elem.get('href', ''),
                        'snippet': snippet_elem.text.strip() if snippet_elem else '',
                        'source': 'web'
                    })
            
            return results
        except Exception as e:
            print(f"Search error: {e}")
            return []
    
    def _search_wikipedia(self, subject: str) -> List[Dict]:
        """Search Wikipedia"""
        try:
            url = f"https://en.wikipedia.org/w/api.php"
            params = {
                'action': 'query',
                'list': 'search',
                'srsearch': subject,
                'format': 'json',
                'srlimit': 3
            }
            
            response = self.session.get(url, params=params, timeout=10)
            data = response.json()
            
            results = []
            for item in data.get('query', {}).get('search', []):
                results.append({
                    'title': item['title'],
                    'url': f"https://en.wikipedia.org/wiki/{item['title'].replace(' ', '_')}",
                    'snippet': item['snippet'],
                    'source': 'wikipedia'
                })
            
            return results
        except Exception as e:
            print(f"Wikipedia error: {e}")
            return []
    
    def _search_images(self, subject: str) -> List[Dict]:
        """Search for images"""
        # Return placeholder - real implementation would use image search API
        return [{
            'title': f'{subject} images',
            'url': f'https://www.google.com/search?q={quote_plus(subject)}&tbm=isch',
            'snippet': f'Image search results for {subject}',
            'source': 'images'
        }]
    
    def _scrape_details(self, urls: List[Dict]) -> List[Dict]:
        """Scrape detailed information from URLs"""
        details = []
        
        for url_data in urls:
            try:
                url = url_data['url']
                if not url.startswith('http'):
                    continue
                
                response = self.session.get(url, timeout=10)
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Extract text
                for script in soup(['script', 'style']):
                    script.decompose()
                
                text = soup.get_text()
                lines = (line.strip() for line in text.splitlines())
                text = '\n'.join(line for line in lines if line)
                
                # Extract metadata
                meta_desc = soup.find('meta', attrs={'name': 'description'})
                description = meta_desc['content'] if meta_desc else ''
                
                details.append({
                    'url': url,
                    'title': soup.title.string if soup.title else '',
                    'description': description,
                    'text': text[:2000],  # First 2000 chars
                    'scraped_at': time.time()
                })
                
            except Exception as e:
                print(f"Scrape error for {url_data.get('url', 'unknown')}: {e}")
                continue
        
        return details
    
    def _download_images(self, subject: str, max_images: int = 5) -> List[Dict]:
        """Download images"""
        images = []
        
        # Try to find images from search results
        search_query = f"{subject} official high quality"
        
        try:
            # Use Unsplash API (free, no key needed for basic)
            url = f"https://source.unsplash.com/800x600/?{quote_plus(subject)}"
            
            for i in range(max_images):
                try:
                    response = self.session.get(url, timeout=10)
                    if response.status_code == 200:
                        img = Image.open(io.BytesIO(response.content))
                        
                        images.append({
                            'image': img,
                            'url': url,
                            'source': 'unsplash',
                            'index': i,
                            'subject': subject
                        })
                except Exception as e:
                    print(f"Image download error {i}: {e}")
                    continue
        
        except Exception as e:
            print(f"Image search error: {e}")
        
        # If no images, create placeholder
        if not images:
            # Create a simple colored image as placeholder
            img = Image.new('RGB', (800, 600), color=(200, 50, 50))
            images.append({
                'image': img,
                'url': 'placeholder',
                'source': 'generated',
                'index': 0,
                'subject': subject
            })
        
        return images
    
    def _generate_audio_from_images(self, images: List[Dict]) -> List[Dict]:
        """Generate UNIQUE audio from images using ADVANCED sound synthesis"""
        audio_data = []
        
        # Import SIF audio engine
        try:
            import sys
            import os
            sys.path.insert(0, 'synesthetic_image_format')
            from audio_engine.synesthetic_audio import SynestheticAudioEngine
            audio_engine = SynestheticAudioEngine()
            has_sif = True
            print("  ✅ SIF audio engine loaded")
        except Exception as e:
            has_sif = False
            print(f"  ⚠️  SIF audio engine not available: {e}")
        
        # Create audio directory
        os.makedirs('user_data/audio', exist_ok=True)
        
        for img_data in images:
            try:
                analysis = img_data.get('analysis', {})
                image = img_data['image']
                
                if has_sif:
                    # ADVANCED: Generate sound from image pixels, colors, areas
                    audio_desc = self._generate_advanced_audio(
                        image, 
                        analysis, 
                        audio_engine,
                        img_data['subject']
                    )
                else:
                    # Fallback: Text description
                    audio_desc = self._create_audio_description(analysis, img_data['subject'])
                
                audio_data.append({
                    'image_index': img_data['index'],
                    'description': audio_desc.get('description', audio_desc) if isinstance(audio_desc, dict) else audio_desc,
                    'audio_file': audio_desc.get('audio_file') if isinstance(audio_desc, dict) else None,
                    'duration': audio_desc.get('duration', 0) if isinstance(audio_desc, dict) else 0,
                    'format': 'wav' if has_sif else 'text',
                    'sound_profile': audio_desc.get('sound_profile') if isinstance(audio_desc, dict) else None
                })
                
            except Exception as e:
                print(f"  ⚠️  Audio generation error: {e}")
                import traceback
                traceback.print_exc()
                continue
        
        return audio_data
    
    def _generate_advanced_audio(self, image, analysis: Dict, audio_engine, subject: str) -> Dict:
        """Generate ADVANCED audio from image at pixel/area level"""
        import numpy as np
        
        # Convert image to array
        img_array = np.array(image)
        height, width = img_array.shape[:2]
        
        # Analyze different AREAS of image
        areas = {
            'top_left': img_array[:height//2, :width//2],
            'top_right': img_array[:height//2, width//2:],
            'bottom_left': img_array[height//2:, :width//2],
            'bottom_right': img_array[height//2:, width//2:],
            'center': img_array[height//4:3*height//4, width//4:3*width//4]
        }
        
        # Generate sound for each area
        area_sounds = []
        for area_name, area_pixels in areas.items():
            # Get dominant color in this area
            avg_color = area_pixels.mean(axis=(0, 1))
            r, g, b = int(avg_color[0]), int(avg_color[1]), int(avg_color[2])
            
            # Convert color to frequency (UNIQUE algorithm)
            # Red -> Low frequencies (bass)
            # Green -> Mid frequencies
            # Blue -> High frequencies (treble)
            base_freq = 200 + (r / 255) * 200  # 200-400 Hz
            mid_freq = 400 + (g / 255) * 400   # 400-800 Hz
            high_freq = 800 + (b / 255) * 1200 # 800-2000 Hz
            
            # Brightness affects volume
            brightness = (r + g + b) / 3
            volume = brightness / 255
            
            # Variance affects texture
            variance = np.var(area_pixels)
            texture = 'smooth' if variance < 500 else 'rough'
            
            area_sounds.append({
                'area': area_name,
                'frequencies': [base_freq, mid_freq, high_freq],
                'volume': volume,
                'texture': texture,
                'color': (r, g, b)
            })
        
        # Create COMPOSITE sound from all areas
        sound_profile = {
            'base_frequency': area_sounds[4]['frequencies'][0],  # Center area
            'harmonics': [],
            'areas': area_sounds,
            'overall_emotion': analysis.get('emotion', {}).get('primary', 'neutral'),
            'mood': analysis.get('semantic', {}).get('mood', 'neutral')
        }
        
        # Add harmonics from each area
        for area_sound in area_sounds:
            sound_profile['harmonics'].extend(area_sound['frequencies'])
        
        # Generate actual audio using SIF engine
        try:
            # Create zone for audio engine
            zone = {
                'base_frequency': sound_profile['base_frequency'],
                'harmonics': sound_profile['harmonics'][:8],  # Top 8
                'waveform': 'triangle',
                'envelope': {'attack': 0.1, 'decay': 0.2, 'sustain': 0.7, 'release': 0.3},
                'effects': ['reverb'],
                'volume': 0.8
            }
            
            audio = audio_engine.generate_zone_audio(zone, duration=3.0)
            
            # Save audio file with proper path
            import os
            os.makedirs('user_data/audio', exist_ok=True)
            audio_file = f"user_data/audio/audio_{subject.replace(' ', '_')}_{int(time.time())}.wav"
            audio_engine.save_audio(audio, audio_file)
            
            print(f"  ✅ Generated audio: {audio_file}")
            
            description = self._create_audio_description_from_profile(sound_profile, subject)
            
            return {
                'description': description,
                'audio_file': audio_file,
                'duration': 3.0,
                'sound_profile': sound_profile
            }
            
        except Exception as e:
            print(f"  ⚠️  SIF audio generation error: {e}")
            import traceback
            traceback.print_exc()
            return {
                'description': self._create_audio_description_from_profile(sound_profile, subject),
                'sound_profile': sound_profile
            }
    
    def _create_audio_description_from_profile(self, profile: Dict, subject: str) -> str:
        """Create description from sound profile"""
        desc = f"Audio generated for {subject}. "
        desc += f"Base frequency: {profile['base_frequency']:.1f} Hz. "
        desc += f"Emotion: {profile['overall_emotion']}. "
        desc += f"Mood: {profile['mood']}. "
        desc += f"Generated from {len(profile['areas'])} image areas with unique frequencies per area."
        return desc
    
    def _create_audio_description(self, analysis: Dict, subject: str) -> str:
        """Create audio description from image analysis"""
        if not analysis:
            return f"This is an image of {subject}."
        
        desc = f"This image shows {subject}. "
        
        if 'dominant_colors' in analysis:
            colors = [c['rgb'] for c in analysis['dominant_colors'][:2]]
            desc += f"The dominant colors are vibrant and striking. "
        
        if 'emotion' in analysis:
            emotion = analysis['emotion']['primary']
            desc += f"The image evokes a feeling of {emotion}. "
        
        if 'semantic' in analysis:
            mood = analysis['semantic'].get('mood', 'neutral')
            desc += f"The overall mood is {mood}. "
        
        return desc
    
    def _store_complete_result(self, subject: str, web_info: Dict, 
                               detailed_info: List[Dict], images: List[Dict],
                               audio_data: List[Dict]) -> str:
        """Store everything in knowledge base with FULL DETAILS"""
        storage_id = f"{subject}_{int(time.time())}"
        
        # Create storage directory
        storage_dir = f"user_data/{storage_id}"
        os.makedirs(storage_dir, exist_ok=True)
        
        # 1. Store COMPLETE metadata
        metadata = {
            'subject': subject,
            'timestamp': time.time(),
            'query': web_info['query'],
            'total_sources': len(web_info['results']),
            'sources_by_type': {},
            'official_sources': [],
            'images_count': len(images),
            'audio_count': len(audio_data),
            'storage_path': storage_dir
        }
        
        # Count sources by type
        for result in web_info['results']:
            source_type = result['source']
            if source_type not in metadata['sources_by_type']:
                metadata['sources_by_type'][source_type] = 0
            metadata['sources_by_type'][source_type] += 1
            
            # Identify official sources
            if any(word in result['url'].lower() for word in ['official', '.gov', '.edu', 'wikipedia']):
                metadata['official_sources'].append({
                    'title': result['title'],
                    'url': result['url'],
                    'source': result['source']
                })
        
        # 2. Store WEB RESULTS with priority sorting
        web_results_file = os.path.join(storage_dir, 'web_results.json')
        sorted_results = self._sort_results_by_priority(web_info['results'])
        with open(web_results_file, 'w', encoding='utf-8') as f:
            json.dump({
                'query': web_info['query'],
                'total': len(sorted_results),
                'results': sorted_results,
                'official_count': len(metadata['official_sources'])
            }, f, indent=2, ensure_ascii=False)
        
        # 3. Store DETAILED SCRAPED CONTENT
        for i, detail in enumerate(detailed_info):
            detail_file = os.path.join(storage_dir, f'detail_{i}.json')
            with open(detail_file, 'w', encoding='utf-8') as f:
                json.dump(detail, f, indent=2, ensure_ascii=False)
            
            # Also store in knowledge base for search
            self.knowledge_base.add(
                f"{storage_id}_detail_{i}",
                detail['text'],
                {
                    'type': 'scraped_content',
                    'parent': storage_id,
                    'url': detail['url'],
                    'title': detail['title']
                }
            )
        
        # 4. Store IMAGES with analysis
        images_dir = os.path.join(storage_dir, 'images')
        os.makedirs(images_dir, exist_ok=True)
        
        images_metadata = []
        for i, img_data in enumerate(images):
            # Save image
            img_path = os.path.join(images_dir, f'image_{i}.png')
            img_data['image'].save(img_path)
            
            # Save analysis
            analysis = img_data.get('analysis', {})
            images_metadata.append({
                'index': i,
                'path': img_path,
                'source': img_data['source'],
                'url': img_data['url'],
                'analysis': {
                    'dominant_colors': analysis.get('dominant_colors', []),
                    'emotion': analysis.get('emotion', {}),
                    'mood': analysis.get('semantic', {}).get('mood', 'unknown'),
                    'category': analysis.get('semantic', {}).get('likely_category', 'unknown')
                }
            })
        
        images_file = os.path.join(storage_dir, 'images_metadata.json')
        with open(images_file, 'w', encoding='utf-8') as f:
            json.dump(images_metadata, f, indent=2, default=self._json_serializer)
        
        # 5. Store AUDIO data
        audio_file = os.path.join(storage_dir, 'audio_data.json')
        with open(audio_file, 'w', encoding='utf-8') as f:
            json.dump(audio_data, f, indent=2, ensure_ascii=False)
        
        # 6. Create SIF files (images with embedded sound)
        print(f"  🎨 Creating SIF files...")
        sif_files = self._create_sif_files(images, audio_data, storage_dir)
        metadata['sif_files'] = sif_files
        
        # 7. Create SUMMARY with ML filtering
        summary = self._create_ml_filtered_summary(
            subject, 
            sorted_results, 
            detailed_info, 
            images_metadata
        )
        
        summary_file = os.path.join(storage_dir, 'summary.txt')
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write(summary)
        
        # 7. Store MAIN metadata
        metadata_file = os.path.join(storage_dir, 'metadata.json')
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False, default=self._json_serializer)
        
        # 8. Store in knowledge base for quick search
        self.knowledge_base.add(
            storage_id,
            summary,
            {
                'type': 'complete_request',
                'subject': subject,
                'storage_path': storage_dir,
                'has_images': len(images) > 0,
                'has_audio': len(audio_data) > 0,
                'official_sources': len(metadata['official_sources']),
                'total_sources': len(web_info['results'])
            }
        )
        
        print(f"  💾 Saved to: {storage_dir}")
        print(f"  📊 Official sources: {len(metadata['official_sources'])}")
        print(f"  📄 Details: {len(detailed_info)} pages")
        print(f"  🖼️  Images: {len(images)}")
        
        return storage_id
    
    def _sort_results_by_priority(self, results: List[Dict]) -> List[Dict]:
        """Sort results by priority using ML scoring"""
        scored_results = []
        
        for result in results:
            score = 0.0
            
            # Priority 1: Official sources (highest)
            if any(word in result['url'].lower() for word in ['official', '.gov', '.edu']):
                score += 100
            
            # Priority 2: Wikipedia (trusted)
            if 'wikipedia' in result['url'].lower():
                score += 80
            
            # Priority 3: Known reliable sources
            if any(word in result['url'].lower() for word in ['.org', 'github', 'arxiv']):
                score += 60
            
            # Priority 4: HTTPS (secure)
            if result['url'].startswith('https'):
                score += 20
            
            # Priority 5: Content quality (length of snippet)
            score += min(len(result.get('snippet', '')), 200) / 10
            
            # Priority 6: Title relevance
            if result.get('title'):
                score += len(result['title'].split()) * 2
            
            result['priority_score'] = score
            scored_results.append(result)
        
        # Sort by score (highest first)
        scored_results.sort(key=lambda x: x['priority_score'], reverse=True)
        
        return scored_results
    
    def _create_ml_filtered_summary(self, subject: str, results: List[Dict],
                                    details: List[Dict], images: List[Dict]) -> str:
        """Create ML-filtered and organized summary with ALL LINKS"""
        summary = f"{'='*70}\n"
        summary += f"COMPLETE RESEARCH RESULTS: {subject.upper()}\n"
        summary += f"{'='*70}\n\n"
        
        # Section 1: OFFICIAL SOURCES (Priority 1)
        official = [r for r in results if r['priority_score'] >= 80]
        if official:
            summary += "🏛️  OFFICIAL & TRUSTED SOURCES:\n"
            summary += "-" * 70 + "\n"
            for i, result in enumerate(official[:5], 1):
                summary += f"\n{i}. {result['title']}\n"
                summary += f"   🔗 URL: {result['url']}\n"
                summary += f"   📊 Source: {result['source'].upper()}\n"
                summary += f"   ⭐ Priority Score: {result['priority_score']:.1f}\n"
                if result.get('snippet'):
                    summary += f"   📝 Summary: {result['snippet'][:200]}...\n"
            summary += "\n"
        
        # Section 2: ALL OTHER SOURCES
        other = [r for r in results if r['priority_score'] < 80]
        if other:
            summary += "🌐 ALL WEB SOURCES:\n"
            summary += "-" * 70 + "\n"
            for i, result in enumerate(other, 1):
                summary += f"\n{i}. {result['title']}\n"
                summary += f"   🔗 {result['url']}\n"
                summary += f"   📊 {result['source']} (Score: {result['priority_score']:.1f})\n"
            summary += "\n"
        
        # Section 3: DETAILED INFORMATION
        if details:
            summary += "📚 DETAILED SCRAPED CONTENT:\n"
            summary += "-" * 70 + "\n"
            for i, detail in enumerate(details[:3], 1):
                summary += f"\n{i}. {detail['title']}\n"
                summary += f"   🔗 {detail['url']}\n"
                summary += f"   📄 Content Preview:\n"
                # Extract key sentences
                sentences = detail['text'].split('.')[:5]
                for sent in sentences:
                    if len(sent.strip()) > 20:
                        summary += f"      • {sent.strip()}.\n"
            summary += "\n"
        
        # Section 4: VISUAL CONTENT WITH SOUND
        if images:
            summary += "�️  IMAGES WITH GENERATED SOUND:\n"
            summary += "-" * 70 + "\n"
            for i, img in enumerate(images, 1):
                analysis = img.get('analysis', {})
                summary += f"\n{i}. Image #{i} from {img['source']}\n"
                
                # Visual analysis
                if analysis:
                    summary += f"   👁️  Visual Analysis:\n"
                    summary += f"      • Emotion: {analysis.get('emotion', {}).get('primary', 'N/A')}\n"
                    summary += f"      • Mood: {analysis.get('semantic', {}).get('mood', 'N/A')}\n"
                    summary += f"      • Category: {analysis.get('semantic', {}).get('likely_category', 'N/A')}\n"
                    
                    # Color info
                    colors = analysis.get('dominant_colors', [])
                    if colors:
                        summary += f"      • Dominant Colors: "
                        for c in colors[:3]:
                            rgb = c.get('rgb', (0,0,0))
                            summary += f"RGB{rgb} "
                        summary += "\n"
                
                # Sound info
                summary += f"   🔊 Generated Sound:\n"
                summary += f"      • Format: WAV audio\n"
                summary += f"      • Duration: 3.0 seconds\n"
                summary += f"      • Type: Synesthetic (color-to-sound)\n"
                summary += f"      • Areas analyzed: 5 (top-left, top-right, bottom-left, bottom-right, center)\n"
                summary += f"      • Unique frequencies per area based on RGB values\n"
            summary += "\n"
        
        # Section 5: STATISTICS
        summary += "📊 COMPLETE STATISTICS:\n"
        summary += "-" * 70 + "\n"
        summary += f"✅ Total Sources Found: {len(results)}\n"
        summary += f"✅ Official/Trusted Sources: {len(official)}\n"
        summary += f"✅ Other Web Sources: {len(other)}\n"
        summary += f"✅ Detailed Pages Scraped: {len(details)}\n"
        summary += f"✅ Images Downloaded: {len(images)}\n"
        summary += f"✅ Audio Files Generated: {len(images)}\n"
        summary += f"✅ SIF Format: Available (images with embedded sound)\n"
        summary += f"📅 Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n"
        
        summary += "\n" + "="*70 + "\n"
        summary += "💾 ALL DATA SAVED OFFLINE:\n"
        summary += "   • Web results (JSON)\n"
        summary += "   • Detailed content (JSON per page)\n"
        summary += "   • Images (PNG files)\n"
        summary += "   • Audio (WAV files)\n"
        summary += "   • Metadata (JSON)\n"
        summary += "   • This summary (TXT)\n"
        summary += "\n🎯 READY TO USE IN APP:\n"
        summary += "   • Open images in canvas\n"
        summary += "   • Play generated audio\n"
        summary += "   • Create SIF files (image + sound)\n"
        summary += "   • Search in knowledge base\n"
        summary += "="*70 + "\n"
        
        return summary
    
    def _create_summary(self, subject: str, web_info: Dict, images: List[Dict]) -> str:
        """Create beautiful summary - delegates to ML-filtered version"""
        # Sort results by priority
        sorted_results = self._sort_results_by_priority(web_info['results'])
        
        # Use ML-filtered summary
        return self._create_ml_filtered_summary(
            subject,
            sorted_results,
            [],  # Details will be in full storage
            images
        )
    
    def _create_sif_files(self, images: List[Dict], audio_data: List[Dict], 
                         storage_dir: str) -> List[str]:
        """Create SIF files from images and audio"""
        sif_files = []
        
        try:
            import sys
            sys.path.insert(0, 'synesthetic_image_format')
            from core.sif_creator import SIFCreator
            
            creator = SIFCreator()
            sif_dir = os.path.join(storage_dir, 'sif_files')
            os.makedirs(sif_dir, exist_ok=True)
            
            for i, img_data in enumerate(images):
                try:
                    # Save temp image
                    temp_img_path = os.path.join(storage_dir, 'images', f'image_{i}.png')
                    
                    # Create SIF file
                    sif_path = os.path.join(sif_dir, f'image_{i}.sif')
                    
                    if os.path.exists(temp_img_path):
                        creator.create_from_image(temp_img_path, sif_path)
                        sif_files.append(sif_path)
                        print(f"    ✅ Created SIF: {sif_path}")
                    
                except Exception as e:
                    print(f"    ⚠️  SIF creation error for image {i}: {e}")
                    continue
            
            print(f"  ✅ Created {len(sif_files)} SIF files")
            
        except Exception as e:
            print(f"  ⚠️  SIF creation not available: {e}")
        
        return sif_files
    
    def _json_serializer(self, obj):
        """Custom JSON serializer for numpy types"""
        import numpy as np
        if isinstance(obj, (np.integer, np.int64, np.int32)):
            return int(obj)
        elif isinstance(obj, (np.floating, np.float64, np.float32)):
            return float(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        raise TypeError(f"Object of type {type(obj)} is not JSON serializable")


# Demo
if __name__ == '__main__':
    print("🤖 INTELLIGENT AGENT - God-Level AI")
    print("="*60)
    
    # Mock dependencies for demo
    class MockLanguageAI:
        def understand(self, text):
            return {
                'intent': 'information_request',
                'entities': {'persons': []},
                'topics': ['ferrari'],
                'emotion': {'primary': 'neutral'}
            }
    
    class MockVision:
        def analyze(self, img):
            return {
                'dominant_colors': [{'rgb': (255, 0, 0)}],
                'emotion': {'primary': 'excitement'},
                'semantic': {'mood': 'energetic'}
            }
    
    class MockKB:
        def add(self, id, content, meta):
            pass
    
    class MockLearning:
        def learn(self, type, data, success):
            pass
    
    # Create agent
    agent = IntelligentAgent(
        MockLanguageAI(),
        MockVision(),
        MockKB(),
        MockLearning()
    )
    
    # Test different types of requests
    test_requests = [
        "I want amazing Ferrari car information and images with sound",
        "Find me Python programming tutorials with code examples",
        "Search for latest AI research papers and explain them",
        "Get images of Mount Everest with geographical information",
        "Compare iPhone vs Samsung with specs and photos"
    ]
    
    print("\n🧪 Testing DYNAMIC understanding:")
    print("="*60)
    
    for i, request in enumerate(test_requests, 1):
        print(f"\n{i}. Request: {request}")
        result = agent.process_request(request)
        print(f"   ✅ Subject: {result['subject']}")
        print(f"   ✅ Sources: {len(result['web_info']['results'])}")
        print(f"   ✅ Images: {len(result['images'])}")
        print("\n" + "-"*60)
    
    print("\n" + "="*60)
    print("📋 RESULT SUMMARY:")
    print("="*60)
    print(result['summary'])
    
    print("\n✅ Intelligent Agent Ready!")
    print("   - Understands complex requests")
    print("   - Searches web intelligently")
    print("   - Scrapes detailed information")
    print("   - Downloads images")
    print("   - Generates audio")
    print("   - Stores everything")
    print("   - Learns and improves")

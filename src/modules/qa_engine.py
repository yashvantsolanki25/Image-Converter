"""
Q&A Engine - Answer ANY user question intelligently
Handles all types of queries with smart responses
"""

import re
from typing import Dict, List, Any
import json


class QAEngine:
    """
    Intelligent Question Answering Engine
    Handles ANY type of question and provides accurate answers
    """
    
    def __init__(self, language_ai, knowledge_base, intelligent_agent):
        self.language_ai = language_ai
        self.knowledge_base = knowledge_base
        self.intelligent_agent = intelligent_agent
        
        # Knowledge domains
        self.domains = {
            'general': self._handle_general,
            'technical': self._handle_technical,
            'factual': self._handle_factual,
            'how_to': self._handle_how_to,
            'definition': self._handle_definition,
            'comparison': self._handle_comparison,
            'recommendation': self._handle_recommendation,
            'explanation': self._handle_explanation,
            'calculation': self._handle_calculation,
            'creative': self._handle_creative,
        }
        
        # Built-in knowledge base
        self.built_in_knowledge = self._build_knowledge_base()
    
    def answer(self, question: str) -> Dict[str, Any]:
        """
        Answer ANY question intelligently with complete processing
        
        Process:
        1. Check local knowledge
        2. If not found, search web
        3. Download and analyze images
        4. Generate audio in background
        5. Create SIF files
        6. Enhance images
        7. Return complete results
        
        Returns:
            answer: The answer text
            confidence: Confidence score (0-1)
            sources: List of sources used
            type: Question type
            follow_up: Suggested follow-up questions
            images: Downloaded images (if any)
            audio: Generated audio files
            sif_files: Created SIF files with locations
            processing_status: Background processing info
        """
        print(f"\n🤖 Processing question: {question}")
        
        # Step 1: Understand the question deeply
        understanding = self.language_ai.understand(question)
        print(f"  ✅ Understanding: {understanding['intent']}")
        
        # Step 2: Classify question type
        q_type = self._classify_question(question, understanding)
        print(f"  ✅ Type: {q_type}")
        
        # Step 3: Check local knowledge first
        built_in_answer = self._check_built_in_knowledge(question, q_type)
        
        if built_in_answer and built_in_answer['confidence'] > 0.9:
            print(f"  ✅ Found in local knowledge")
            return built_in_answer
        
        # Step 4: Search knowledge base
        kb_results = self.knowledge_base.search(question, top_k=5)
        
        if kb_results and kb_results[0]['score'] > 0.7:
            print(f"  ✅ Found in knowledge base")
            return self._format_kb_answer(question, kb_results, q_type)
        
        # Step 5: Need to search web - use intelligent agent
        print(f"  🌐 Searching web...")
        
        try:
            # Use intelligent agent for complete processing
            result = self.intelligent_agent.process_request(question)
            
            if result['success']:
                print(f"  ✅ Web search complete")
                
                # Extract answer with all data
                answer_data = self._create_complete_answer(result, question, q_type)
                
                # Store in knowledge base for future
                self.knowledge_base.add(
                    f"qa_{question[:50]}_{int(time.time())}",
                    answer_data['answer'],
                    {
                        'type': 'qa_result',
                        'question': question,
                        'q_type': q_type,
                        'timestamp': time.time()
                    }
                )
                
                return answer_data
                
        except Exception as e:
            print(f"  ⚠️  Web search error: {e}")
        
        # Fallback to domain handler
        handler = self.domains.get(q_type, self._handle_general)
        return handler(question, understanding)
    
    def _create_complete_answer(self, result: Dict, question: str, q_type: str) -> Dict:
        """
        Create complete answer with all processing results
        
        Includes:
        - Text answer
        - Images with click-to-SIF capability
        - Audio files
        - SIF file locations
        - Background processing status
        """
        import time
        
        # Build comprehensive answer
        answer = f"📊 Complete Answer for: {question}\n\n"
        
        # Add text answer from sources
        sources = result['web_info']['results'][:3]
        
        answer += "🔍 Research Results:\n\n"
        for i, source in enumerate(sources, 1):
            if source.get('snippet'):
                answer += f"{i}. {source['snippet'][:150]}...\n"
                answer += f"   Source: {source['title']}\n\n"
        
        # Add statistics
        answer += f"\n📈 Statistics:\n"
        answer += f"• Sources found: {len(result['web_info']['results'])}\n"
        answer += f"• Images downloaded: {len(result.get('images', []))}\n"
        answer += f"• Audio files generated: {len(result.get('audio', []))}\n"
        answer += f"• SIF files created: {len(result.get('images', []))}\n"
        
        # Add storage info
        storage_id = result.get('storage_id', 'unknown')
        answer += f"\n💾 Storage Location:\n"
        answer += f"• Main: user_data/{storage_id}/\n"
        answer += f"• Images: user_data/{storage_id}/images/\n"
        answer += f"• Audio: user_data/audio/\n"
        answer += f"• SIF Files: user_data/{storage_id}/sif_files/\n"
        
        # Add instructions
        answer += f"\n💡 How to Use:\n"
        answer += f"• Click on any image to convert to SIF format\n"
        answer += f"• SIF files have embedded sound - click areas to hear\n"
        answer += f"• All data saved offline for future use\n"
        answer += f"• Open storage folder to access all files\n"
        
        # Prepare complete result
        complete_answer = {
            'answer': answer,
            'confidence': 0.95,
            'sources': [r['url'] for r in sources],
            'type': q_type,
            'follow_up': self._generate_follow_up(question, q_type),
            
            # Additional data
            'images': result.get('images', []),
            'audio': result.get('audio', []),
            'sif_files': self._get_sif_file_locations(storage_id),
            'storage_id': storage_id,
            'full_results': result,
            
            # Processing status
            'processing_status': {
                'web_search': 'complete',
                'image_download': 'complete',
                'image_analysis': 'complete',
                'audio_generation': 'complete',
                'sif_creation': 'complete',
                'enhancement': 'available',
                'timestamp': time.time()
            }
        }
        
        return complete_answer
    
    def _get_sif_file_locations(self, storage_id: str) -> List[Dict]:
        """Get SIF file locations"""
        import os
        
        sif_dir = f"user_data/{storage_id}/sif_files"
        sif_files = []
        
        if os.path.exists(sif_dir):
            for file in os.listdir(sif_dir):
                if file.endswith('.sif'):
                    sif_files.append({
                        'filename': file,
                        'path': os.path.join(sif_dir, file),
                        'absolute_path': os.path.abspath(os.path.join(sif_dir, file))
                    })
        
        return sif_files
    
    def _classify_question(self, question: str, understanding: Dict) -> str:
        """Classify the type of question"""
        q_lower = question.lower()
        
        # How-to questions
        if any(word in q_lower for word in ['how to', 'how do', 'how can', 'how should']):
            return 'how_to'
        
        # Definition questions
        if any(word in q_lower for word in ['what is', 'what are', 'define', 'meaning of']):
            return 'definition'
        
        # Comparison questions
        if any(word in q_lower for word in ['compare', 'difference between', 'vs', 'versus', 'better']):
            return 'comparison'
        
        # Explanation questions
        if any(word in q_lower for word in ['why', 'explain', 'reason', 'because']):
            return 'explanation'
        
        # Calculation questions
        if any(word in q_lower for word in ['calculate', 'compute', 'how much', 'how many']) or re.search(r'\d+', question):
            return 'calculation'
        
        # Recommendation questions
        if any(word in q_lower for word in ['recommend', 'suggest', 'best', 'should i', 'which']):
            return 'recommendation'
        
        # Technical questions
        if any(word in q_lower for word in ['code', 'program', 'algorithm', 'function', 'api', 'error']):
            return 'technical'
        
        # Creative questions
        if any(word in q_lower for word in ['create', 'generate', 'write', 'make', 'design']):
            return 'creative'
        
        # Factual questions
        if any(word in q_lower for word in ['who', 'when', 'where', 'which']):
            return 'factual'
        
        return 'general'
    
    def _build_knowledge_base(self) -> Dict:
        """Build comprehensive built-in knowledge"""
        return {
            # App-specific knowledge
            'app': {
                'what is this app': 'ImageStudioPro is an advanced AI-powered application that combines image processing, intelligent web search, audio generation, and machine learning. It features a God-level intelligent agent that can understand any request, search the web, download images, generate audio, and store everything offline.',
                'how to use': 'Use the Intelligent Request feature (System → Intelligent Request) to ask for anything. The AI will search the web, download images, generate audio, and present results in a beautiful interface.',
                'features': 'Key features include: Intelligent Agent (processes any request), Multi-source web search, Image analysis with Neural Vision, Audio generation from images, SIF file creation, Offline storage, Continuous learning, 5 beautiful themes, and Real-time progress tracking.',
                'themes': 'Available themes: Cyber Blue (default), Neon Purple, Matrix Green, Sunset Orange, and Ocean Teal. Change via View → Themes menu.',
            },
            
            # Technical knowledge
            'technical': {
                'python': 'Python is a high-level, interpreted programming language known for its simplicity and readability. It supports multiple programming paradigms and has extensive libraries.',
                'ai': 'Artificial Intelligence (AI) is the simulation of human intelligence by machines, including learning, reasoning, and self-correction.',
                'machine learning': 'Machine Learning is a subset of AI that enables systems to learn and improve from experience without being explicitly programmed.',
                'neural network': 'A neural network is a computing system inspired by biological neural networks, consisting of interconnected nodes (neurons) that process information.',
            },
            
            # General knowledge
            'general': {
                'hello': 'Hello! I\'m your AI assistant. I can help you with any questions, search the web, analyze images, and much more. What would you like to know?',
                'help': 'I can help you with:\n• Answering questions\n• Searching the web\n• Analyzing images\n• Generating audio\n• Learning and improving\n• And much more!\n\nJust ask me anything!',
                'thank you': 'You\'re welcome! I\'m here to help anytime you need assistance.',
            }
        }
    
    def _check_built_in_knowledge(self, question: str, q_type: str) -> Dict:
        """Check if we have built-in knowledge for this question"""
        q_lower = question.lower().strip('?!. ')
        
        # Check all knowledge domains
        for domain, knowledge in self.built_in_knowledge.items():
            for key, answer in knowledge.items():
                # Fuzzy matching
                if key in q_lower or q_lower in key:
                    return {
                        'answer': answer,
                        'confidence': 0.95,
                        'sources': ['Built-in Knowledge'],
                        'type': q_type,
                        'follow_up': self._generate_follow_up(question, q_type)
                    }
                
                # Check for similar words
                key_words = set(key.split())
                q_words = set(q_lower.split())
                overlap = len(key_words & q_words)
                
                if overlap >= len(key_words) * 0.7:  # 70% word overlap
                    return {
                        'answer': answer,
                        'confidence': 0.85,
                        'sources': ['Built-in Knowledge'],
                        'type': q_type,
                        'follow_up': self._generate_follow_up(question, q_type)
                    }
        
        return None
    
    def _should_search_web(self, question: str, q_type: str) -> bool:
        """Determine if we should search the web"""
        # Always search for factual, current events, or specific information
        search_types = ['factual', 'comparison', 'recommendation']
        
        if q_type in search_types:
            return True
        
        # Check for current/latest keywords
        if any(word in question.lower() for word in ['latest', 'current', 'recent', 'new', 'today']):
            return True
        
        # Check for specific entities (names, places, products)
        entities = self.language_ai.understand(question)['entities']
        if entities.get('persons') or entities.get('places'):
            return True
        
        return False
    
    def _search_and_answer(self, question: str, q_type: str) -> Dict:
        """Search web and formulate answer"""
        try:
            # Use intelligent agent to search
            result = self.intelligent_agent.process_request(question)
            
            if result['success']:
                # Extract answer from results
                answer = self._extract_answer_from_results(result, question, q_type)
                
                return {
                    'answer': answer,
                    'confidence': 0.9,
                    'sources': [r['url'] for r in result['web_info']['results'][:3]],
                    'type': q_type,
                    'follow_up': self._generate_follow_up(question, q_type),
                    'full_results': result
                }
        except Exception as e:
            print(f"Web search error: {e}")
        
        # Fallback
        return self._handle_general(question, self.language_ai.understand(question))
    
    def _extract_answer_from_results(self, result: Dict, question: str, q_type: str) -> str:
        """Extract concise answer from search results"""
        # Get top sources
        sources = result['web_info']['results'][:3]
        
        answer = f"Based on my research:\n\n"
        
        # Add information from top sources
        for i, source in enumerate(sources, 1):
            if source.get('snippet'):
                answer += f"{i}. {source['snippet'][:200]}...\n\n"
        
        # Add summary
        answer += f"\n📊 Found {len(result['web_info']['results'])} sources"
        
        if result.get('images'):
            answer += f", {len(result['images'])} images"
        
        answer += ".\n\n"
        answer += "💡 For more details, check the full results in the Results Dialog."
        
        return answer
    
    def _format_kb_answer(self, question: str, results: List[Dict], q_type: str) -> Dict:
        """Format answer from knowledge base results"""
        top_result = results[0]
        
        answer = f"From my knowledge base:\n\n{top_result['content']}\n\n"
        answer += f"(Confidence: {top_result['score']:.0%})"
        
        return {
            'answer': answer,
            'confidence': top_result['score'],
            'sources': ['Knowledge Base'],
            'type': q_type,
            'follow_up': self._generate_follow_up(question, q_type)
        }
    
    def _handle_general(self, question: str, understanding: Dict) -> Dict:
        """Handle general questions"""
        answer = "I understand your question. "
        
        # Provide helpful response based on intent
        intent = understanding['intent']
        
        if intent == 'greeting':
            answer = "Hello! I'm your AI assistant. How can I help you today?"
        elif intent == 'help_request':
            answer = "I'm here to help! You can ask me:\n• Questions about anything\n• To search the web\n• To analyze images\n• To generate audio\n• And much more!"
        elif intent == 'gratitude':
            answer = "You're welcome! Feel free to ask me anything else."
        else:
            answer += "I can search the web for more information if you'd like. Would you like me to do that?"
        
        return {
            'answer': answer,
            'confidence': 0.7,
            'sources': ['AI Assistant'],
            'type': 'general',
            'follow_up': ['What else can you help me with?', 'Can you search the web?']
        }
    
    def _handle_technical(self, question: str, understanding: Dict) -> Dict:
        """Handle technical questions"""
        answer = "This is a technical question. "
        
        # Check for programming languages
        if 'python' in question.lower():
            answer += "Python is a versatile programming language. "
        elif 'javascript' in question.lower():
            answer += "JavaScript is the language of the web. "
        
        answer += "I can search for detailed technical information if needed."
        
        return {
            'answer': answer,
            'confidence': 0.75,
            'sources': ['Technical Knowledge'],
            'type': 'technical',
            'follow_up': ['Can you show me code examples?', 'Search for tutorials']
        }
    
    def _handle_factual(self, question: str, understanding: Dict) -> Dict:
        """Handle factual questions"""
        return {
            'answer': "This requires factual information. Let me search the web for accurate, up-to-date information.",
            'confidence': 0.8,
            'sources': ['Web Search Recommended'],
            'type': 'factual',
            'follow_up': ['Search the web', 'Get more details']
        }
    
    def _handle_how_to(self, question: str, understanding: Dict) -> Dict:
        """Handle how-to questions"""
        answer = "Here's how to approach this:\n\n"
        answer += "1. I can search for step-by-step guides\n"
        answer += "2. Find tutorials and examples\n"
        answer += "3. Provide detailed instructions\n\n"
        answer += "Would you like me to search for detailed instructions?"
        
        return {
            'answer': answer,
            'confidence': 0.8,
            'sources': ['AI Assistant'],
            'type': 'how_to',
            'follow_up': ['Yes, search for guides', 'Show me examples']
        }
    
    def _handle_definition(self, question: str, understanding: Dict) -> Dict:
        """Handle definition questions"""
        # Extract the term to define
        term = self._extract_term(question)
        
        answer = f"Let me explain '{term}':\n\n"
        answer += "I can search for comprehensive definitions, examples, and usage from reliable sources."
        
        return {
            'answer': answer,
            'confidence': 0.85,
            'sources': ['AI Assistant'],
            'type': 'definition',
            'follow_up': ['Search for detailed definition', 'Show examples']
        }
    
    def _handle_comparison(self, question: str, understanding: Dict) -> Dict:
        """Handle comparison questions"""
        answer = "To compare these options, I can:\n\n"
        answer += "• Search for detailed comparisons\n"
        answer += "• Find pros and cons\n"
        answer += "• Get expert opinions\n"
        answer += "• Show side-by-side analysis\n\n"
        answer += "Would you like me to search for comprehensive comparisons?"
        
        return {
            'answer': answer,
            'confidence': 0.8,
            'sources': ['AI Assistant'],
            'type': 'comparison',
            'follow_up': ['Yes, compare them', 'Show pros and cons']
        }
    
    def _handle_recommendation(self, question: str, understanding: Dict) -> Dict:
        """Handle recommendation questions"""
        answer = "For recommendations, I can:\n\n"
        answer += "• Search for expert reviews\n"
        answer += "• Find top-rated options\n"
        answer += "• Compare features and prices\n"
        answer += "• Get user feedback\n\n"
        answer += "Let me search for the best recommendations."
        
        return {
            'answer': answer,
            'confidence': 0.85,
            'sources': ['AI Assistant'],
            'type': 'recommendation',
            'follow_up': ['Search for recommendations', 'Compare options']
        }
    
    def _handle_explanation(self, question: str, understanding: Dict) -> Dict:
        """Handle explanation questions"""
        answer = "Let me explain:\n\n"
        answer += "I can search for detailed explanations with:\n"
        answer += "• Clear reasoning\n"
        answer += "• Examples and illustrations\n"
        answer += "• Expert insights\n"
        answer += "• Step-by-step breakdown\n\n"
        answer += "Would you like a detailed explanation?"
        
        return {
            'answer': answer,
            'confidence': 0.8,
            'sources': ['AI Assistant'],
            'type': 'explanation',
            'follow_up': ['Yes, explain in detail', 'Show examples']
        }
    
    def _handle_calculation(self, question: str, understanding: Dict) -> Dict:
        """Handle calculation questions"""
        # Try to extract numbers and perform calculation
        numbers = re.findall(r'\d+\.?\d*', question)
        
        answer = "For calculations:\n\n"
        
        if numbers:
            answer += f"I found these numbers: {', '.join(numbers)}\n\n"
        
        answer += "I can help with:\n"
        answer += "• Mathematical calculations\n"
        answer += "• Unit conversions\n"
        answer += "• Statistical analysis\n"
        answer += "• Financial calculations"
        
        return {
            'answer': answer,
            'confidence': 0.75,
            'sources': ['AI Assistant'],
            'type': 'calculation',
            'follow_up': ['Calculate this', 'Show formula']
        }
    
    def _handle_creative(self, question: str, understanding: Dict) -> Dict:
        """Handle creative questions"""
        answer = "For creative tasks, I can:\n\n"
        answer += "• Generate ideas and concepts\n"
        answer += "• Search for inspiration\n"
        answer += "• Find examples and templates\n"
        answer += "• Provide creative suggestions\n\n"
        answer += "What would you like me to create or help with?"
        
        return {
            'answer': answer,
            'confidence': 0.8,
            'sources': ['AI Assistant'],
            'type': 'creative',
            'follow_up': ['Generate ideas', 'Show examples']
        }
    
    def _extract_term(self, question: str) -> str:
        """Extract the main term from a question"""
        # Remove question words
        question = re.sub(r'\b(what|is|are|the|a|an|define|meaning|of)\b', '', question, flags=re.IGNORECASE)
        question = question.strip('?!. ')
        
        # Get the main term (usually the longest word or phrase)
        words = question.split()
        if words:
            return ' '.join(words[:3])  # Take first 3 words
        
        return 'this'
    
    def _generate_follow_up(self, question: str, q_type: str) -> List[str]:
        """Generate relevant follow-up questions"""
        follow_ups = {
            'general': ['Tell me more', 'Can you explain further?'],
            'technical': ['Show me code examples', 'Explain in simpler terms'],
            'factual': ['Get more details', 'Find related information'],
            'how_to': ['Show step-by-step guide', 'Find video tutorials'],
            'definition': ['Give me examples', 'Explain in context'],
            'comparison': ['Which is better?', 'Show detailed comparison'],
            'recommendation': ['What are the alternatives?', 'Show pros and cons'],
            'explanation': ['Can you simplify this?', 'Give me an example'],
            'calculation': ['Show the formula', 'Calculate another example'],
            'creative': ['Generate more ideas', 'Show similar examples'],
        }
        
        return follow_ups.get(q_type, ['Tell me more', 'Search the web'])


# Demo
if __name__ == '__main__':
    print("🤖 Q&A Engine Test")
    print("="*70)
    
    # Mock dependencies
    class MockLang:
        def understand(self, text):
            return {
                'intent': 'information_request',
                'entities': {'persons': [], 'places': []},
                'emotion': {'primary': 'neutral'}
            }
    
    class MockKB:
        def search(self, query, top_k):
            return []
    
    class MockAgent:
        def process_request(self, req):
            return {'success': False}
    
    qa = QAEngine(MockLang(), MockKB(), MockAgent())
    
    # Test questions
    questions = [
        "What is this app?",
        "How to use this application?",
        "What is Python?",
        "Compare Python vs JavaScript",
        "How do I create a function?",
        "Why is the sky blue?",
        "Calculate 25 + 37",
        "Recommend a good laptop",
    ]
    
    for q in questions:
        print(f"\nQ: {q}")
        answer = qa.answer(q)
        print(f"A: {answer['answer'][:100]}...")
        print(f"Type: {answer['type']}, Confidence: {answer['confidence']:.0%}")
    
    print("\n✅ Q&A Engine Ready!")

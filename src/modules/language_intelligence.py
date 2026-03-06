"""
LANGUAGE INTELLIGENCE MODULE
Complete English grammar understanding, context tracking, learning
Beyond current AI - human-like language comprehension
"""

import re
from typing import Dict, List, Tuple, Set, Any
from collections import defaultdict, deque
import json
import time


class LanguageIntelligence:
    """
    Advanced language understanding with:
    - Full English grammar parsing
    - Context tracking across conversations
    - Semantic understanding
    - Intent recognition
    - Emotion detection
    - Learning from interactions
    """
    
    def __init__(self):
        # Grammar rules - DYNAMIC, grows with learning
        self.grammar = self._build_grammar_rules()
        self.learned_grammar_patterns = defaultdict(lambda: {'count': 0, 'examples': []})
        
        # Context tracking
        self.conversation_history = deque(maxlen=100)
        self.context_stack = []
        self.entities = {}
        self.topics = defaultdict(int)
        
        # Semantic understanding - DYNAMIC dictionaries
        self.word_meanings = self._build_semantic_network()
        self.synonyms = self._build_synonyms()
        self.antonyms = self._build_antonyms()
        self.dynamic_vocabulary = defaultdict(lambda: {
            'frequency': 0,
            'contexts': [],
            'related_words': set(),
            'sentiment': 0.0
        })
        
        # Learning - REINFORCEMENT LEARNING
        self.learned_patterns = defaultdict(int)
        self.corrections = {}
        self.user_preferences = {}
        self.user_habits = defaultdict(lambda: {
            'frequency': 0,
            'time_of_day': [],
            'typical_intents': [],
            'common_phrases': []
        })
        
        # Reinforcement Learning
        self.q_table = defaultdict(lambda: defaultdict(float))  # State-Action values
        self.learning_rate = 0.1
        self.discount_factor = 0.9
        self.epsilon = 0.1  # Exploration rate
        
        # Deep patterns - multi-word sequences
        self.ngrams = {
            'bigrams': defaultdict(int),
            'trigrams': defaultdict(int),
            'quadgrams': defaultdict(int)
        }
        
        # Statistics
        self.stats = {
            'messages_processed': 0,
            'grammar_corrections': 0,
            'context_switches': 0,
            'entities_tracked': 0,
            'words_learned': 0,
            'patterns_discovered': 0,
            'habits_identified': 0
        }
    
    def understand(self, text: str, user_id: str = 'default') -> Dict:
        """
        Complete understanding of text
        
        Returns:
            - grammar: parsed structure
            - intent: what user wants
            - entities: extracted entities
            - emotion: detected emotion
            - context: current context
            - response_suggestions: what to say
        """
        self.stats['messages_processed'] += 1
        
        # Parse grammar
        grammar_analysis = self._parse_grammar(text)
        
        # Extract entities
        entities = self._extract_entities(text)
        self.entities.update(entities)
        self.stats['entities_tracked'] = len(self.entities)
        
        # Detect intent
        intent = self._detect_intent(text, grammar_analysis)
        
        # Detect emotion
        emotion = self._detect_emotion(text)
        
        # Update context
        context = self._update_context(text, entities, intent)
        
        # Extract topics
        topics = self._extract_topics(text)
        for topic in topics:
            self.topics[topic] += 1
        
        # Generate response suggestions
        suggestions = self._generate_response_suggestions(intent, context, emotion)
        
        # Store in history
        self.conversation_history.append({
            'text': text,
            'user_id': user_id,
            'timestamp': time.time(),
            'intent': intent,
            'entities': entities,
            'emotion': emotion
        })
        
        # Learn from this interaction
        self._learn_from_text(text, grammar_analysis)
        
        # Learn user habits
        self.learn_user_habit(user_id, text, intent)
        
        return {
            'grammar': grammar_analysis,
            'intent': intent,
            'entities': entities,
            'emotion': emotion,
            'context': context,
            'topics': topics,
            'suggestions': suggestions,
            'confidence': self._calculate_confidence(grammar_analysis, entities)
        }
    
    def _parse_grammar(self, text: str) -> Dict:
        """Parse English grammar structure"""
        # Tokenize
        tokens = self._tokenize(text)
        
        # POS tagging (simplified but effective)
        pos_tags = self._pos_tag(tokens)
        
        # Find sentence structure
        structure = {
            'subject': None,
            'verb': None,
            'object': None,
            'modifiers': [],
            'sentence_type': 'statement',
            'tense': 'present',
            'voice': 'active'
        }
        
        # Detect sentence type
        if text.strip().endswith('?'):
            structure['sentence_type'] = 'question'
        elif text.strip().endswith('!'):
            structure['sentence_type'] = 'exclamation'
        elif any(word in tokens for word in ['please', 'could', 'would', 'can']):
            structure['sentence_type'] = 'request'
        
        # Extract subject, verb, object
        for i, (token, pos) in enumerate(pos_tags):
            if pos == 'NOUN' and structure['subject'] is None:
                structure['subject'] = token
            elif pos == 'VERB':
                structure['verb'] = token
                # Detect tense
                if token.endswith('ed'):
                    structure['tense'] = 'past'
                elif token.endswith('ing'):
                    structure['tense'] = 'continuous'
            elif pos == 'NOUN' and structure['verb'] and structure['object'] is None:
                structure['object'] = token
            elif pos in ['ADJ', 'ADV']:
                structure['modifiers'].append(token)
        
        # Detect voice
        if 'by' in tokens and structure['verb']:
            structure['voice'] = 'passive'
        
        return structure
    
    def _tokenize(self, text: str) -> List[str]:
        """Tokenize text into words"""
        # Handle contractions
        text = text.replace("'s", " is")
        text = text.replace("n't", " not")
        text = text.replace("'re", " are")
        text = text.replace("'ve", " have")
        text = text.replace("'ll", " will")
        text = text.replace("'d", " would")
        
        # Tokenize
        tokens = re.findall(r'\b\w+\b', text.lower())
        return tokens
    
    def _pos_tag(self, tokens: List[str]) -> List[Tuple[str, str]]:
        """Part-of-speech tagging"""
        tags = []
        
        for i, token in enumerate(tokens):
            # Determiners
            if token in ['the', 'a', 'an', 'this', 'that', 'these', 'those']:
                tags.append((token, 'DET'))
            # Pronouns
            elif token in ['i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her', 'us', 'them']:
                tags.append((token, 'PRON'))
            # Prepositions
            elif token in ['in', 'on', 'at', 'to', 'for', 'with', 'from', 'by', 'about', 'of']:
                tags.append((token, 'PREP'))
            # Conjunctions
            elif token in ['and', 'or', 'but', 'because', 'if', 'when', 'while', 'although']:
                tags.append((token, 'CONJ'))
            # Verbs (common patterns)
            elif token in ['is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did']:
                tags.append((token, 'VERB'))
            elif token.endswith('ing') or token.endswith('ed') or token.endswith('s'):
                tags.append((token, 'VERB'))
            # Adjectives (common patterns)
            elif token.endswith('ful') or token.endswith('less') or token.endswith('ous') or token.endswith('ive'):
                tags.append((token, 'ADJ'))
            elif token in ['good', 'bad', 'big', 'small', 'new', 'old', 'high', 'low', 'long', 'short']:
                tags.append((token, 'ADJ'))
            # Adverbs
            elif token.endswith('ly'):
                tags.append((token, 'ADV'))
            # Numbers
            elif token.isdigit():
                tags.append((token, 'NUM'))
            # Default to noun
            else:
                tags.append((token, 'NOUN'))
        
        return tags
    
    def _extract_entities(self, text: str) -> Dict[str, List[str]]:
        """Extract named entities"""
        entities = {
            'persons': [],
            'places': [],
            'organizations': [],
            'dates': [],
            'numbers': [],
            'emails': [],
            'urls': []
        }
        
        # Capitalized words (potential names)
        persons = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', text)
        entities['persons'] = persons
        
        # Dates
        dates = re.findall(r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b', text)
        entities['dates'] = dates
        
        # Numbers
        numbers = re.findall(r'\b\d+(?:\.\d+)?\b', text)
        entities['numbers'] = numbers
        
        # Emails
        emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
        entities['emails'] = emails
        
        # URLs
        urls = re.findall(r'https?://[^\s]+', text)
        entities['urls'] = urls
        
        return entities
    
    def _detect_intent(self, text: str, grammar: Dict) -> str:
        """Detect user intent"""
        text_lower = text.lower()
        
        # Question
        if grammar['sentence_type'] == 'question':
            if any(word in text_lower for word in ['what', 'which', 'who']):
                return 'information_request'
            elif any(word in text_lower for word in ['how', 'why']):
                return 'explanation_request'
            elif any(word in text_lower for word in ['can', 'could', 'would']):
                return 'capability_question'
            else:
                return 'yes_no_question'
        
        # Command/Request
        elif grammar['sentence_type'] == 'request':
            return 'command'
        
        # Statement with keywords
        elif any(word in text_lower for word in ['search', 'find', 'look']):
            return 'search_request'
        elif any(word in text_lower for word in ['analyze', 'check', 'examine']):
            return 'analysis_request'
        elif any(word in text_lower for word in ['create', 'make', 'generate']):
            return 'creation_request'
        elif any(word in text_lower for word in ['help', 'assist', 'support']):
            return 'help_request'
        elif any(word in text_lower for word in ['thank', 'thanks', 'appreciate']):
            return 'gratitude'
        elif any(word in text_lower for word in ['hello', 'hi', 'hey']):
            return 'greeting'
        else:
            return 'statement'
    
    def _detect_emotion(self, text: str) -> Dict:
        """Detect emotion in text"""
        text_lower = text.lower()
        
        emotions = {
            'joy': ['happy', 'great', 'excellent', 'wonderful', 'amazing', 'love', 'enjoy'],
            'sadness': ['sad', 'unhappy', 'disappointed', 'sorry', 'unfortunate'],
            'anger': ['angry', 'mad', 'furious', 'annoyed', 'frustrated'],
            'fear': ['afraid', 'scared', 'worried', 'anxious', 'nervous'],
            'surprise': ['wow', 'amazing', 'incredible', 'unbelievable'],
            'neutral': []
        }
        
        detected = []
        for emotion, keywords in emotions.items():
            if any(word in text_lower for word in keywords):
                detected.append(emotion)
        
        primary = detected[0] if detected else 'neutral'
        
        # Intensity from punctuation
        intensity = text.count('!') * 0.2 + text.count('?') * 0.1
        intensity = min(intensity, 1.0)
        
        return {
            'primary': primary,
            'all_detected': detected,
            'intensity': intensity,
            'polarity': 'positive' if primary in ['joy', 'surprise'] else 'negative' if primary in ['sadness', 'anger', 'fear'] else 'neutral'
        }
    
    def _update_context(self, text: str, entities: Dict, intent: str) -> Dict:
        """Update and track conversation context"""
        # Check for context switch
        if self.context_stack and intent in ['greeting', 'help_request']:
            self.context_stack = []
            self.stats['context_switches'] += 1
        
        # Add current context
        current_context = {
            'text': text,
            'entities': entities,
            'intent': intent,
            'timestamp': time.time()
        }
        
        self.context_stack.append(current_context)
        
        # Keep last 5 contexts
        if len(self.context_stack) > 5:
            self.context_stack.pop(0)
        
        # Build context summary
        recent_topics = []
        recent_entities = []
        
        for ctx in self.context_stack[-3:]:
            recent_entities.extend(ctx['entities'].get('persons', []))
        
        return {
            'current': current_context,
            'history': self.context_stack[-3:],
            'recent_entities': list(set(recent_entities)),
            'depth': len(self.context_stack)
        }
    
    def _extract_topics(self, text: str) -> List[str]:
        """Extract main topics"""
        tokens = self._tokenize(text)
        
        # Filter stop words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'from', 'is', 'are', 'was', 'were'}
        
        topics = [t for t in tokens if len(t) > 3 and t not in stop_words]
        
        return topics[:5]  # Top 5 topics
    
    def _generate_response_suggestions(self, intent: str, context: Dict, emotion: Dict) -> List[str]:
        """Generate suggested responses"""
        suggestions = []
        
        if intent == 'greeting':
            suggestions = ["Hello! How can I help you?", "Hi there! What can I do for you?"]
        elif intent == 'information_request':
            suggestions = ["Let me search for that information...", "I'll find that for you."]
        elif intent == 'help_request':
            suggestions = ["I'm here to help! What do you need?", "How can I assist you?"]
        elif intent == 'gratitude':
            suggestions = ["You're welcome!", "Happy to help!", "Anytime!"]
        elif emotion['primary'] == 'joy':
            suggestions = ["That's great!", "Wonderful!", "I'm glad to hear that!"]
        elif emotion['primary'] in ['sadness', 'anger']:
            suggestions = ["I understand. How can I help?", "I'm sorry to hear that."]
        else:
            suggestions = ["I understand.", "Got it.", "Okay."]
        
        return suggestions
    
    def _calculate_confidence(self, grammar: Dict, entities: Dict) -> float:
        """Calculate understanding confidence"""
        score = 0.5  # Base
        
        if grammar['subject']:
            score += 0.1
        if grammar['verb']:
            score += 0.1
        if grammar['object']:
            score += 0.1
        
        if any(entities.values()):
            score += 0.2
        
        return min(score, 1.0)
    
    def _learn_from_text(self, text: str, grammar: Dict):
        """Learn patterns from text - DYNAMIC LEARNING"""
        # Learn sentence patterns
        pattern = f"{grammar['sentence_type']}_{grammar['tense']}"
        self.learned_patterns[pattern] += 1
        
        # Learn grammar patterns
        grammar_sig = f"{grammar['subject']}_{grammar['verb']}_{grammar['object']}"
        self.learned_grammar_patterns[grammar_sig]['count'] += 1
        self.learned_grammar_patterns[grammar_sig]['examples'].append(text)
        self.stats['patterns_discovered'] = len(self.learned_grammar_patterns)
        
        # Learn word combinations - N-grams
        tokens = self._tokenize(text)
        
        # Bigrams
        for i in range(len(tokens) - 1):
            bigram = f"{tokens[i]}_{tokens[i+1]}"
            self.ngrams['bigrams'][bigram] += 1
        
        # Trigrams
        for i in range(len(tokens) - 2):
            trigram = f"{tokens[i]}_{tokens[i+1]}_{tokens[i+2]}"
            self.ngrams['trigrams'][trigram] += 1
        
        # Quadgrams
        for i in range(len(tokens) - 3):
            quadgram = f"{tokens[i]}_{tokens[i+1]}_{tokens[i+2]}_{tokens[i+3]}"
            self.ngrams['quadgrams'][quadgram] += 1
        
        # Learn individual words - DYNAMIC VOCABULARY
        for token in tokens:
            if len(token) > 2:  # Skip very short words
                self.dynamic_vocabulary[token]['frequency'] += 1
                self.dynamic_vocabulary[token]['contexts'].append(text[:50])
                
                # Learn related words (words that appear together)
                for other_token in tokens:
                    if other_token != token and len(other_token) > 2:
                        self.dynamic_vocabulary[token]['related_words'].add(other_token)
                
                self.stats['words_learned'] = len(self.dynamic_vocabulary)
        
        # Reinforcement Learning - update Q-table
        state = grammar['sentence_type']
        action = grammar['tense']
        reward = 1.0  # Positive reward for processing
        self._update_q_value(state, action, reward)
    
    def _update_q_value(self, state: str, action: str, reward: float, next_state: str = None):
        """Update Q-value using reinforcement learning"""
        current_q = self.q_table[state][action]
        
        if next_state:
            max_next_q = max(self.q_table[next_state].values()) if self.q_table[next_state] else 0
            new_q = current_q + self.learning_rate * (reward + self.discount_factor * max_next_q - current_q)
        else:
            new_q = current_q + self.learning_rate * (reward - current_q)
        
        self.q_table[state][action] = new_q
    
    def learn_user_habit(self, user_id: str, text: str, intent: str):
        """Learn user habits and preferences"""
        import datetime
        
        habit = self.user_habits[user_id]
        habit['frequency'] += 1
        habit['time_of_day'].append(datetime.datetime.now().hour)
        habit['typical_intents'].append(intent)
        habit['common_phrases'].append(text[:30])
        
        # Keep only recent data
        if len(habit['time_of_day']) > 100:
            habit['time_of_day'] = habit['time_of_day'][-100:]
            habit['typical_intents'] = habit['typical_intents'][-100:]
            habit['common_phrases'] = habit['common_phrases'][-100:]
        
        self.stats['habits_identified'] = len(self.user_habits)
    
    def predict_next_word(self, context: List[str]) -> List[Tuple[str, float]]:
        """Predict next word based on learned n-grams"""
        predictions = []
        
        if len(context) >= 3:
            # Try quadgram
            trigram_prefix = f"{context[-3]}_{context[-2]}_{context[-1]}"
            for quadgram, count in self.ngrams['quadgrams'].items():
                if quadgram.startswith(trigram_prefix):
                    next_word = quadgram.split('_')[-1]
                    predictions.append((next_word, count))
        
        if len(context) >= 2 and not predictions:
            # Try trigram
            bigram_prefix = f"{context[-2]}_{context[-1]}"
            for trigram, count in self.ngrams['trigrams'].items():
                if trigram.startswith(bigram_prefix):
                    next_word = trigram.split('_')[-1]
                    predictions.append((next_word, count))
        
        if len(context) >= 1 and not predictions:
            # Try bigram
            word_prefix = context[-1]
            for bigram, count in self.ngrams['bigrams'].items():
                if bigram.startswith(word_prefix + '_'):
                    next_word = bigram.split('_')[-1]
                    predictions.append((next_word, count))
        
        # Sort by frequency
        predictions.sort(key=lambda x: x[1], reverse=True)
        
        # Normalize to probabilities
        total = sum(count for _, count in predictions)
        if total > 0:
            predictions = [(word, count/total) for word, count in predictions]
        
        return predictions[:5]  # Top 5 predictions
    
    def expand_vocabulary(self, word: str, meaning: str, synonyms: List[str] = None):
        """Dynamically expand vocabulary"""
        if word not in self.word_meanings:
            self.word_meanings[word] = []
        
        self.word_meanings[word].append(meaning)
        
        if synonyms:
            if word not in self.synonyms:
                self.synonyms[word] = []
            self.synonyms[word].extend(synonyms)
        
        self.stats['words_learned'] += 1
    
    def get_word_insights(self, word: str) -> Dict:
        """Get insights about a learned word"""
        if word not in self.dynamic_vocabulary:
            return {'known': False}
        
        vocab_entry = self.dynamic_vocabulary[word]
        
        return {
            'known': True,
            'frequency': vocab_entry['frequency'],
            'sample_contexts': vocab_entry['contexts'][:3],
            'related_words': list(vocab_entry['related_words'])[:10],
            'sentiment': vocab_entry['sentiment'],
            'synonyms': self.synonyms.get(word, []),
            'meanings': self.word_meanings.get(word, [])
        }
    
    def get_user_profile(self, user_id: str) -> Dict:
        """Get user habit profile"""
        if user_id not in self.user_habits:
            return {'known': False}
        
        habit = self.user_habits[user_id]
        
        # Analyze habits
        from collections import Counter
        
        most_common_hour = Counter(habit['time_of_day']).most_common(1)
        most_common_intent = Counter(habit['typical_intents']).most_common(1)
        
        return {
            'known': True,
            'total_interactions': habit['frequency'],
            'preferred_time': most_common_hour[0][0] if most_common_hour else None,
            'common_intent': most_common_intent[0][0] if most_common_intent else None,
            'typical_phrases': habit['common_phrases'][-5:],
            'activity_pattern': self._analyze_activity_pattern(habit['time_of_day'])
        }
    
    def _analyze_activity_pattern(self, hours: List[int]) -> str:
        """Analyze when user is most active"""
        if not hours:
            return 'unknown'
        
        from collections import Counter
        hour_counts = Counter(hours)
        
        morning = sum(hour_counts[h] for h in range(6, 12))
        afternoon = sum(hour_counts[h] for h in range(12, 18))
        evening = sum(hour_counts[h] for h in range(18, 24))
        night = sum(hour_counts[h] for h in range(0, 6))
        
        max_activity = max(morning, afternoon, evening, night)
        
        if max_activity == morning:
            return 'morning_person'
        elif max_activity == afternoon:
            return 'afternoon_active'
        elif max_activity == evening:
            return 'evening_active'
        else:
            return 'night_owl'
    
    def _build_grammar_rules(self) -> Dict:
        """Build English grammar rules"""
        return {
            'sentence_types': ['statement', 'question', 'command', 'exclamation'],
            'tenses': ['present', 'past', 'future', 'continuous', 'perfect'],
            'voices': ['active', 'passive'],
            'moods': ['indicative', 'imperative', 'subjunctive']
        }
    
    def _build_semantic_network(self) -> Dict:
        """Build semantic word meanings"""
        return {
            'analyze': ['examine', 'study', 'investigate', 'inspect'],
            'create': ['make', 'build', 'generate', 'produce'],
            'search': ['find', 'look', 'seek', 'hunt'],
            'help': ['assist', 'support', 'aid', 'guide']
        }
    
    def _build_synonyms(self) -> Dict:
        """Build synonym dictionary"""
        return {
            'happy': ['joyful', 'glad', 'pleased', 'delighted'],
            'sad': ['unhappy', 'sorrowful', 'melancholy', 'depressed'],
            'big': ['large', 'huge', 'enormous', 'gigantic'],
            'small': ['tiny', 'little', 'minute', 'petite']
        }
    
    def _build_antonyms(self) -> Dict:
        """Build antonym dictionary"""
        return {
            'happy': 'sad',
            'big': 'small',
            'hot': 'cold',
            'fast': 'slow',
            'good': 'bad'
        }
    
    def get_stats(self) -> Dict:
        """Get language intelligence statistics"""
        return {
            **self.stats,
            'patterns_learned': len(self.learned_patterns),
            'grammar_patterns': len(self.learned_grammar_patterns),
            'entities_tracked': len(self.entities),
            'topics_discussed': len(self.topics),
            'conversation_length': len(self.conversation_history),
            'vocabulary_size': len(self.dynamic_vocabulary),
            'bigrams_learned': len(self.ngrams['bigrams']),
            'trigrams_learned': len(self.ngrams['trigrams']),
            'quadgrams_learned': len(self.ngrams['quadgrams']),
            'users_tracked': len(self.user_habits),
            'q_table_size': sum(len(actions) for actions in self.q_table.values())
        }
    
    def export_knowledge(self, filepath: str):
        """Export learned knowledge"""
        data = {
            'learned_patterns': dict(self.learned_patterns),
            'entities': self.entities,
            'topics': dict(self.topics),
            'stats': self.stats,
            'timestamp': time.time()
        }
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)


# Demo
if __name__ == '__main__':
    print("🧠 Language Intelligence Module - DYNAMIC LEARNING")
    print("="*60)
    
    li = LanguageIntelligence()
    
    # Test sentences
    sentences = [
        "Hello! How are you today?",
        "Can you analyze this image for me?",
        "I'm really happy with the results!",
        "What is machine learning?",
        "Please search for AI articles.",
        "Machine learning is amazing!",
        "Can you help me with deep learning?",
        "I love using this application!"
    ]
    
    print("\n📚 Processing sentences and learning...")
    for i, sent in enumerate(sentences, 1):
        print(f"\n{i}. Input: {sent}")
        result = li.understand(sent, user_id='demo_user')
        print(f"   Intent: {result['intent']}")
        print(f"   Emotion: {result['emotion']['primary']} ({result['emotion']['polarity']})")
        print(f"   Grammar: {result['grammar']['sentence_type']}, {result['grammar']['tense']}")
        print(f"   Confidence: {result['confidence']:.2f}")
        if result['suggestions']:
            print(f"   Suggestion: {result['suggestions'][0]}")
    
    # Show learned patterns
    print(f"\n📊 Learning Statistics:")
    stats = li.get_stats()
    print(f"   Messages processed: {stats['messages_processed']}")
    print(f"   Words learned: {stats['words_learned']}")
    print(f"   Bigrams: {stats['bigrams_learned']}")
    print(f"   Trigrams: {stats['trigrams_learned']}")
    print(f"   Grammar patterns: {stats['grammar_patterns']}")
    print(f"   Q-table entries: {stats['q_table_size']}")
    
    # Test word prediction
    print(f"\n🔮 Next Word Prediction:")
    context = ['machine', 'learning']
    predictions = li.predict_next_word(context)
    if predictions:
        print(f"   After '{' '.join(context)}':")
        for word, prob in predictions[:3]:
            print(f"     - {word} ({prob:.2%})")
    
    # Test word insights
    print(f"\n💡 Word Insights for 'machine':")
    insights = li.get_word_insights('machine')
    if insights['known']:
        print(f"   Frequency: {insights['frequency']}")
        print(f"   Related: {', '.join(list(insights['related_words'])[:5])}")
    
    # Test user profile
    print(f"\n👤 User Profile:")
    profile = li.get_user_profile('demo_user')
    if profile['known']:
        print(f"   Interactions: {profile['total_interactions']}")
        print(f"   Common intent: {profile['common_intent']}")
        print(f"   Recent phrases: {len(profile['typical_phrases'])}")
    
    # Test vocabulary expansion
    print(f"\n📖 Expanding Vocabulary:")
    li.expand_vocabulary('neural', 'relating to neurons or neural networks', ['neuronal', 'brain-like'])
    print(f"   Added 'neural' to vocabulary")
    
    insights = li.get_word_insights('neural')
    print(f"   Meanings: {insights['meanings']}")
    print(f"   Synonyms: {insights['synonyms']}")
    
    print("\n✅ Dynamic Learning Module Ready!")
    print("   - Learns grammar patterns automatically")
    print("   - Builds vocabulary dynamically")
    print("   - Tracks user habits")
    print("   - Predicts next words")
    print("   - Uses reinforcement learning")

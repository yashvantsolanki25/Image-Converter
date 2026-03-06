"""
Intelligent Word & Meaning Creator: Generates new words, meanings, and concepts through permutations and semantic analysis.
Optimized for low-end devices: Lightweight NLP, NumPy-based computations, no heavy models.
"""

import json
import os
import random
from typing import List, Dict, Any, Optional, Tuple
from collections import defaultdict
import numpy as np
from itertools import permutations, combinations


class WordCreator:
    """
    AI-driven word and meaning creation engine.
    Uses alphabet permutations, semantic blending, and emergent language generation.
    """

    def __init__(self, vocab_file: str = "word_vocab.json"):
        self.vocab_file = vocab_file
        self.vocabulary = defaultdict(dict)  # word -> {'meaning': str, 'roots': list, 'created': timestamp}
        self.alphabet = 'abcdefghijklmnopqrstuvwxyz'
        self.load_vocabulary()

    def load_vocabulary(self):
        """Load custom vocabulary."""
        if os.path.exists(self.vocab_file):
            try:
                with open(self.vocab_file, 'r') as f:
                    self.vocabulary.update(json.load(f))
            except json.JSONDecodeError:
                pass

    def save_vocabulary(self):
        """Save vocabulary."""
        with open(self.vocab_file, 'w') as f:
            json.dump(dict(self.vocabulary), f, indent=2)

    def create_word_from_permutation(self, base_words: List[str], max_length: int = 8) -> str:
        """
        Create new word by permuting alphabets from base words.
        Novel approach: Semantic blending with permutation constraints.
        """
        if not base_words:
            return self._random_permutation(max_length)

        # Extract unique letters from base words
        letters = set()
        for word in base_words:
            letters.update(word.lower())

        # Generate permutations with constraints
        available_letters = list(letters.intersection(set(self.alphabet)))
        if len(available_letters) < 3:
            available_letters = list(self.alphabet)  # Fallback

        # Create word by combining meaningful segments
        segments = []
        for word in base_words[:3]:  # Limit for efficiency
            segments.extend(self._extract_segments(word))

        # Permute and combine
        new_word = self._blend_segments(segments, max_length)
        return new_word if new_word else self._random_permutation(max_length)

    def _extract_segments(self, word: str) -> List[str]:
        """Extract meaningful segments (syllables-like)."""
        vowels = 'aeiou'
        segments = []
        current = ''
        for char in word.lower():
            current += char
            if char in vowels and len(current) >= 2:
                segments.append(current)
                current = ''
        if current:
            segments.append(current)
        return segments[:3]  # Limit

    def _blend_segments(self, segments: List[str], max_length: int) -> str:
        """Blend segments into a new word."""
        if not segments:
            return ''

        # Select and combine segments
        selected = random.sample(segments, min(3, len(segments)))
        blended = ''.join(selected)
        return blended[:max_length] if len(blended) > max_length else blended

    def _random_permutation(self, length: int) -> str:
        """Generate random permutation word."""
        return ''.join(random.choices(self.alphabet, k=length))

    def generate_meaning(self, word: str, context: Dict[str, Any]) -> str:
        """
        Generate meaning for a word based on context and semantic analysis.
        Uses simple heuristics for low-end compatibility.
        """
        # Analyze word structure
        vowels = sum(1 for c in word if c in 'aeiou')
        consonants = len(word) - vowels
        length = len(word)

        # Context-based meaning
        meanings = []
        if 'image' in context.get('domain', ''):
            meanings.extend(['visual pattern', 'color essence', 'pixel harmony'])
        if 'ai' in context.get('domain', ''):
            meanings.extend(['intelligent process', 'learning algorithm', 'conscious computation'])

        # Structural meaning
        if vowels > consonants:
            meanings.append('flowing concept')
        if length > 6:
            meanings.append('complex idea')
        if any(word.count(c) > 1 for c in word):
            meanings.append('resonant pattern')

        # Combine
        base_meaning = random.choice(meanings) if meanings else 'emergent concept'
        return f"A {base_meaning} representing {word} in {context.get('domain', 'universal')} context."

    def create_concept(self, roots: List[str], context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a complete concept: word + meaning + metadata.
        """
        word = self.create_word_from_permutation(roots)
        meaning = self.generate_meaning(word, context)

        concept = {
            'word': word,
            'meaning': meaning,
            'roots': roots,
            'context': context,
            'created': np.datetime64('now').astype(str)
        }

        # Store in vocabulary
        self.vocabulary[word] = {
            'meaning': meaning,
            'roots': roots,
            'created': concept['created']
        }
        self.save_vocabulary()

        return concept

    def evolve_language(self, concepts: List[Dict[str, Any]]) -> List[str]:
        """
        Evolve mini-language from concepts.
        Generate sentences using created words.
        """
        if not concepts:
            return []

        sentences = []
        for _ in range(min(5, len(concepts))):  # Limit for low-end
            words = [c['word'] for c in random.sample(concepts, min(3, len(concepts)))]
            structure = random.choice([
                f"The {words[0]} embodies {words[1] if len(words)>1 else 'essence'}.",
                f"{words[0].capitalize()} and {words[1] if len(words)>1 else words[0]} create harmony.",
                f"Through {words[0]}, we perceive {words[1] if len(words)>1 else 'reality'}."
            ])
            sentences.append(structure)

        return sentences

    def analyze_semantic_distance(self, word1: str, word2: str) -> float:
        """
        Compute semantic distance using letter overlap (simplified for low-end).
        """
        set1 = set(word1.lower())
        set2 = set(word2.lower())
        intersection = len(set1.intersection(set2))
        union = len(set1.union(set2))
        return 1.0 - (intersection / union) if union > 0 else 1.0


# Example usage
if __name__ == "__main__":
    creator = WordCreator()
    concept = creator.create_concept(['blur', 'ripple'], {'domain': 'image processing'})
    print("Created Concept:", concept)
    sentences = creator.evolve_language([concept])
    print("Evolved Language:", sentences)
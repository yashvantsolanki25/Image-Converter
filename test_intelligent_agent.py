#!/usr/bin/env python3
"""
Test Intelligent Agent - Complete Workflow
"""

import sys
sys.path.insert(0, '.')

from src.modules import (
    QuantumKnowledgeBase,
    NeuralVisionEngine,
    AdaptiveLearningCore,
    LanguageIntelligence,
    IntelligentAgent
)

print("🤖 TESTING INTELLIGENT AGENT - Complete Workflow")
print("="*70)

# Initialize modules
print("\n1️⃣  Initializing modules...")
knowledge_base = QuantumKnowledgeBase()
vision_engine = NeuralVisionEngine()
learning_core = AdaptiveLearningCore()
language_ai = LanguageIntelligence()

print("  ✅ Quantum Knowledge Base")
print("  ✅ Neural Vision Engine")
print("  ✅ Adaptive Learning Core")
print("  ✅ Language Intelligence")

# Create intelligent agent
print("\n2️⃣  Creating Intelligent Agent...")
agent = IntelligentAgent(
    language_ai,
    vision_engine,
    knowledge_base,
    learning_core
)
print("  ✅ Intelligent Agent Ready")

# Test with a simple request
print("\n3️⃣  Testing with request: 'Python programming tutorials'")
print("-"*70)

try:
    result = agent.process_request("Python programming tutorials with images")
    
    print("\n4️⃣  Results:")
    print(f"  ✅ Success: {result['success']}")
    print(f"  ✅ Subject: {result['subject']}")
    print(f"  ✅ Web Sources: {len(result['web_info']['results'])}")
    print(f"  ✅ Images: {len(result['images'])}")
    print(f"  ✅ Audio Files: {len(result['audio'])}")
    print(f"  ✅ Storage ID: {result['storage_id']}")
    
    # Check audio files
    audio_with_files = [a for a in result['audio'] if a.get('audio_file')]
    print(f"  ✅ Audio WAV Files: {len(audio_with_files)}")
    
    if audio_with_files:
        print("\n5️⃣  Audio Files Generated:")
        for audio in audio_with_files:
            print(f"    🔊 {audio['audio_file']}")
            print(f"       Duration: {audio['duration']:.1f}s")
            print(f"       Format: {audio['format']}")
    
    # Check SIF files
    import os
    sif_dir = f"user_data/{result['storage_id']}/sif_files"
    if os.path.exists(sif_dir):
        sif_files = [f for f in os.listdir(sif_dir) if f.endswith('.sif')]
        print(f"\n6️⃣  SIF Files Created: {len(sif_files)}")
        for sif in sif_files:
            print(f"    🎨 {sif}")
    
    print("\n" + "="*70)
    print("✅ INTELLIGENT AGENT TEST COMPLETE!")
    print("="*70)
    
    print("\n📊 Summary Preview:")
    print(result['summary'][:500] + "...")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()

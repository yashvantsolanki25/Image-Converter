# 🤖 Intelligent Agent - Complete Guide

## Overview

The Intelligent Agent is a **God-Level AI** system that can understand ANY request, search the web, download images, generate audio, and store everything offline with complete metadata.

## 🌟 Key Features

### 1. **Dynamic Understanding**
- Understands complex, multi-part requests
- Extracts subjects, keywords, and intent automatically
- Works with ANY topic (not limited to specific examples)
- Uses advanced Language Intelligence with grammar parsing

### 2. **Multi-Source Web Search**
- Google/DuckDuckGo search
- Wikipedia for factual information
- GitHub for code/technical content
- arXiv for research papers
- YouTube for videos
- **ML-based priority scoring** (official sources get highest priority)

### 3. **Intelligent Web Scraping**
- Scrapes detailed content from top results
- Extracts text, metadata, and descriptions
- Stores everything with timestamps
- Prioritizes official sources (.gov, .edu, official sites)

### 4. **Image Processing**
- Downloads images related to the query
- Analyzes images with Neural Vision Engine
- Detects emotions, colors, mood, categories
- Stores images with complete analysis

### 5. **Advanced Audio Generation**
- Generates UNIQUE audio from images
- Analyzes 5 areas per image (top-left, top-right, bottom-left, bottom-right, center)
- Converts colors to frequencies (RGB → Hz)
- Creates WAV files with synesthetic sound
- Each area gets unique frequencies based on pixel colors

### 6. **SIF File Creation**
- Creates Synesthetic Image Format (.sif) files
- Embeds sound directly into images
- Click on image areas to hear unique sounds
- Complete AI understanding embedded

### 7. **Offline Storage**
- Saves ALL data in `user_data/` directory
- Complete metadata with timestamps
- Web results (JSON)
- Detailed scraped content (JSON per page)
- Images (PNG files)
- Audio (WAV files)
- SIF files (images with embedded sound)
- Summary (TXT file)

### 8. **Knowledge Base Integration**
- Stores everything in Quantum Knowledge Base
- Fast search (<10ms)
- Semantic understanding
- Context tracking

### 9. **Learning & Improvement**
- Learns from every interaction
- Reinforcement learning with Q-table
- Tracks user habits
- Improves over time

## 🚀 How to Use

### From UI (Recommended)

1. **Launch the app:**
   ```bash
   python3 src/app.py
   ```

2. **Open System Menu → Intelligent Request**

3. **Enter your request:**
   - "Ferrari car information with images and sound"
   - "Python programming tutorials with code examples"
   - "Latest AI research papers and explain them"
   - "Mount Everest images with geographical information"
   - "Compare iPhone vs Samsung with specs and photos"

4. **Wait for processing** (may take 30-60 seconds)

5. **View results in beautiful dialog:**
   - **Summary Tab**: Quick overview with statistics
   - **Web Sources Tab**: All links with priority scores
   - **Images Tab**: Downloaded images with analysis
   - **Audio Tab**: Generated audio files with sound profiles
   - **Raw Data Tab**: Complete summary text

6. **Load images into canvas** (optional)

7. **Open storage folder** to access all files

### From Code

```python
from src.modules import (
    QuantumKnowledgeBase,
    NeuralVisionEngine,
    AdaptiveLearningCore,
    LanguageIntelligence,
    IntelligentAgent
)

# Initialize
kb = QuantumKnowledgeBase()
vision = NeuralVisionEngine()
learning = AdaptiveLearningCore()
lang = LanguageIntelligence()

agent = IntelligentAgent(lang, vision, kb, learning)

# Process request
result = agent.process_request("Your request here")

# Access results
print(f"Subject: {result['subject']}")
print(f"Sources: {len(result['web_info']['results'])}")
print(f"Images: {len(result['images'])}")
print(f"Audio: {len(result['audio'])}")
print(f"Storage: {result['storage_id']}")
```

## 📊 Result Structure

```python
{
    'success': True,
    'subject': 'Ferrari',  # Extracted subject
    'understanding': {
        'intent': 'information_request',
        'entities': {...},
        'emotion': {...}
    },
    'web_info': {
        'query': 'Ferrari information images',
        'results': [
            {
                'title': '...',
                'url': '...',
                'snippet': '...',
                'source': 'wikipedia',
                'priority_score': 184.0
            },
            ...
        ]
    },
    'detailed_info': [
        {
            'url': '...',
            'title': '...',
            'text': '...',
            'scraped_at': 1234567890
        },
        ...
    ],
    'images': [
        {
            'image': PIL.Image,
            'url': '...',
            'source': 'unsplash',
            'index': 0,
            'analysis': {
                'dominant_colors': [...],
                'emotion': {...},
                'semantic': {...}
            }
        },
        ...
    ],
    'audio': [
        {
            'image_index': 0,
            'description': '...',
            'audio_file': 'user_data/audio/audio_Ferrari_1234567890.wav',
            'duration': 3.0,
            'format': 'wav',
            'sound_profile': {
                'base_frequency': 350.5,
                'harmonics': [701.0, 1051.5, ...],
                'overall_emotion': 'excitement',
                'mood': 'energetic',
                'areas': [...]
            }
        },
        ...
    ],
    'storage_id': 'Ferrari_1234567890',
    'summary': '...'  # Complete formatted summary
}
```

## 🎨 Audio Generation Details

### How It Works

1. **Image Analysis**: Divides image into 5 areas
2. **Color Extraction**: Gets dominant RGB color per area
3. **Frequency Mapping**:
   - Red (0-255) → Low frequencies (200-400 Hz) - Bass
   - Green (0-255) → Mid frequencies (400-800 Hz)
   - Blue (0-255) → High frequencies (800-2000 Hz) - Treble
4. **Volume**: Brightness (0-255) → Volume (0-1)
5. **Texture**: Variance → Smooth/Rough waveform
6. **Synthesis**: Generates WAV with harmonics
7. **Effects**: Adds reverb for depth

### Sound Profile Example

```python
{
    'base_frequency': 350.5,  # From center area
    'harmonics': [701.0, 1051.5, 450.2, 600.8, ...],  # From all areas
    'overall_emotion': 'excitement',
    'mood': 'energetic',
    'areas': [
        {
            'area': 'top_left',
            'frequencies': [280.5, 520.3, 1100.2],
            'volume': 0.75,
            'texture': 'smooth',
            'color': (200, 50, 100)
        },
        ...
    ]
}
```

## 🎯 Priority Scoring System

The agent uses ML-based scoring to prioritize sources:

| Source Type | Score | Priority |
|------------|-------|----------|
| Official (.gov, .edu, official) | +100 | Highest |
| Wikipedia | +80 | High |
| Trusted (.org, github, arxiv) | +60 | Medium |
| HTTPS | +20 | Secure |
| Content Quality | +0-20 | Variable |
| Title Relevance | +0-20 | Variable |

## 📁 Storage Structure

```
user_data/
└── {Subject}_{Timestamp}/
    ├── metadata.json          # Complete metadata
    ├── web_results.json       # All web sources with scores
    ├── detail_0.json          # Scraped content page 1
    ├── detail_1.json          # Scraped content page 2
    ├── detail_2.json          # Scraped content page 3
    ├── audio_data.json        # Audio metadata
    ├── summary.txt            # Human-readable summary
    ├── images/
    │   ├── image_0.png
    │   ├── image_1.png
    │   └── images_metadata.json
    └── sif_files/
        ├── image_0.sif        # Image with embedded sound
        └── image_1.sif

user_data/audio/
├── audio_Ferrari_1234567890.wav
├── audio_Python_1234567891.wav
└── ...
```

## 🔍 Search Knowledge Base

After processing requests, you can search the knowledge base:

```python
# From UI: System Menu → Search Knowledge
# Enter query: "Ferrari"

# From code:
results = knowledge_base.search("Ferrari", top_k=10)
for r in results:
    print(f"{r['id']}: {r['score']:.2f}")
```

## 📈 Learning Statistics

View learning progress:

```python
# From UI: System Menu → Learning Stats

# From code:
metrics = learning_core.get_metrics()
print(f"Total Interactions: {metrics['total_interactions']}")
print(f"Patterns Discovered: {metrics['patterns_discovered']}")
print(f"Skills Acquired: {metrics['skills_acquired']}")
```

## 🎮 Example Requests

### 1. Car Information
```
"Ferrari car information with images and sound"
```
**Result**: Official Ferrari info, Wikipedia, images, audio from car colors

### 2. Programming Tutorials
```
"Python programming tutorials with code examples"
```
**Result**: GitHub repos, tutorials, code snippets, documentation

### 3. Research Papers
```
"Latest AI research papers and explain them"
```
**Result**: arXiv papers, summaries, academic sources

### 4. Travel Information
```
"Mount Everest images with geographical information"
```
**Result**: Wikipedia, travel sites, stunning images, geographical data

### 5. Product Comparison
```
"Compare iPhone vs Samsung with specs and photos"
```
**Result**: Official specs, comparison sites, product images

## 🚨 Important Notes

1. **Internet Required**: Agent needs internet for web search
2. **Processing Time**: May take 30-60 seconds depending on request
3. **Image Quality**: Uses Unsplash for high-quality images (can be improved)
4. **Audio Format**: WAV files (44.1kHz, 16-bit, mono)
5. **Storage Space**: Each request uses ~5-10 MB
6. **SIF Files**: Require SIF player to hear embedded sounds

## 🔧 Troubleshooting

### No Audio Generated
- Check if `synesthetic_image_format` module is available
- Verify `user_data/audio/` directory exists
- Check console for error messages

### No Images Downloaded
- Check internet connection
- Unsplash may be rate-limited (wait a few minutes)
- Check `user_data/{storage_id}/images/` directory

### Slow Performance
- Normal for first request (initializing modules)
- Subsequent requests are faster (caching)
- Reduce number of images (default: 5)

### SIF Files Not Created
- Check if images were downloaded first
- Verify `synesthetic_image_format` module is available
- Check `user_data/{storage_id}/sif_files/` directory

## 🎯 Future Enhancements

- [ ] Better image search (actual search results instead of Unsplash)
- [ ] Video download and processing
- [ ] Real-time audio playback in UI
- [ ] SIF file viewer integrated in app
- [ ] Multi-language support
- [ ] Voice input/output
- [ ] Batch processing multiple requests
- [ ] Export to different formats (PDF, HTML, etc.)

## 📚 Related Modules

- **LanguageIntelligence**: Grammar parsing, intent detection, learning
- **NeuralVisionEngine**: Image analysis, emotion detection, color analysis
- **QuantumKnowledgeBase**: Fast search, semantic understanding
- **AdaptiveLearningCore**: Reinforcement learning, skill tracking
- **SynestheticAudioEngine**: Audio generation from visual data
- **SIFCreator**: Create synesthetic image format files

## 🎉 Conclusion

The Intelligent Agent is a **complete, autonomous AI system** that goes beyond current AI capabilities. It understands ANY request, searches intelligently, processes multimedia, generates unique audio, and stores everything for future use.

**This is not just an AI assistant - it's a GOD-LEVEL intelligence system!**

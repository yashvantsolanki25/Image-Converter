# 📋 SIF Format Specification v1.0

## File Structure

### Header (256 bytes)
```
Offset | Size | Description
-------|------|------------
0x00   | 4    | Magic number: "SIF\0"
0x04   | 2    | Version (major.minor)
0x06   | 4    | Image width
0x0A   | 4    | Image height
0x0E   | 4    | Number of audio zones
0x12   | 4    | Offset to image data
0x16   | 4    | Offset to AI data
0x1A   | 4    | Offset to audio data
0x1E   | 4    | Compression type (0=none, 1=PNG, 2=JPEG)
0x22   | 8    | Creation timestamp
0x2A   | 32   | Creator signature
0x4A   | 182  | Reserved for future use
```

### Image Data Section
- Compressed image data (PNG/JPEG)
- Original visual content

### AI Understanding Section
```json
{
  "objects": [
    {
      "id": 1,
      "class": "person",
      "bbox": [x, y, w, h],
      "confidence": 0.95,
      "attributes": ["smiling", "young"],
      "emotion": "happy",
      "audio_zone_id": 1
    }
  ],
  "colors": [
    {
      "rgb": [255, 100, 50],
      "percentage": 15.3,
      "emotion": "energetic",
      "frequency": 440.0
    }
  ],
  "scene": {
    "type": "outdoor",
    "mood": "peaceful",
    "time_of_day": "sunset",
    "weather": "clear"
  },
  "composition": {
    "golden_ratio": 0.85,
    "rule_of_thirds": 0.92,
    "balance": "asymmetric"
  }
}
```

### Audio Map Section
```json
{
  "zones": [
    {
      "id": 1,
      "polygon": [[x1,y1], [x2,y2], ...],
      "base_frequency": 440.0,
      "harmonics": [880.0, 1320.0],
      "waveform": "sine",
      "envelope": {
        "attack": 0.1,
        "decay": 0.2,
        "sustain": 0.7,
        "release": 0.3
      },
      "effects": ["reverb", "chorus"],
      "volume": 0.8
    }
  ],
  "global": {
    "tempo": 120,
    "key": "C major",
    "mood": "uplifting"
  }
}
```

### Metadata Section
```json
{
  "version": "1.0",
  "created": "2024-01-01T12:00:00Z",
  "creator": "ImageStudioPro",
  "ai_model": "YOLOv5 + CLIP",
  "audio_engine": "SynestheticEngine v1.0",
  "tags": ["nature", "sunset", "peaceful"],
  "description": "A peaceful sunset scene",
  "license": "CC-BY-4.0"
}
```

## Audio Generation Rules

### Color to Frequency Mapping
```
Red (0°):     261.63 Hz (C4)
Orange (30°): 293.66 Hz (D4)
Yellow (60°): 329.63 Hz (E4)
Green (120°): 349.23 Hz (F4)
Cyan (180°):  392.00 Hz (G4)
Blue (240°):  440.00 Hz (A4)
Purple (300°): 493.88 Hz (B4)
```

### Object to Sound Texture
```
Person:     Warm pad with vibrato
Animal:     Natural samples (bark, meow, etc.)
Vehicle:    Mechanical synthesis
Nature:     Ambient textures
Building:   Resonant tones
Water:      Flowing noise
Fire:       Crackling synthesis
Sky:        Ethereal pads
```

### Emotion to Musical Quality
```
Happy:      Major chords, bright timbre
Sad:        Minor chords, dark timbre
Angry:      Dissonant, harsh
Peaceful:   Consonant, soft
Excited:    Fast tempo, high energy
Calm:       Slow tempo, low energy
```

## Compression

- Image: PNG (lossless) or JPEG (lossy)
- AI Data: JSON with gzip compression
- Audio Data: Custom binary format with delta encoding

## Compatibility

- Backward compatible: Can extract regular image
- Forward compatible: Reserved fields for future features
- Cross-platform: Big-endian byte order

## Security

- Digital signature support
- Checksum validation
- Encryption support (AES-256)

---

**Version**: 1.0
**Status**: Draft Specification
**Last Updated**: 2024

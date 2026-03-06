"""
Synesthetic Image Format (SIF)
The world's first audio-visual image format

Create images that can be heard!
"""

__version__ = '1.0.0'
__author__ = 'ImageStudioPro Team'

from .core.sif_creator import SIFCreator
from .core.sif_player import SIFPlayer
from .audio_engine.synesthetic_audio import SynestheticAudioEngine

__all__ = ['SIFCreator', 'SIFPlayer', 'SynestheticAudioEngine']

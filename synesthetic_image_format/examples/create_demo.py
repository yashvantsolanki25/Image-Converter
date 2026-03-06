"""
Demo script to create example SIF files
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from PIL import Image, ImageDraw
import numpy as np
from core.sif_creator import SIFCreator


def create_gradient_image(width=800, height=600):
    """Create a colorful gradient image for demo"""
    img = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(img)
    
    # Create rainbow gradient
    for y in range(height):
        # Calculate hue based on y position
        hue = int((y / height) * 255)
        
        # Create color gradient
        for x in range(width):
            # Vary saturation and value based on x
            sat = int((x / width) * 255)
            val = 255
            
            # Convert HSV to RGB (simplified)
            import colorsys
            r, g, b = colorsys.hsv_to_rgb(hue/255, sat/255, val/255)
            color = (int(r*255), int(g*255), int(b*255))
            
            draw.point((x, y), fill=color)
    
    return img


def create_geometric_image(width=800, height=600):
    """Create geometric shapes image"""
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    # Red circle
    draw.ellipse([50, 50, 250, 250], fill='red', outline='darkred', width=3)
    
    # Blue square
    draw.rectangle([300, 50, 500, 250], fill='blue', outline='darkblue', width=3)
    
    # Green triangle
    draw.polygon([(550, 250), (750, 250), (650, 50)], 
                 fill='green', outline='darkgreen')
    
    # Yellow circle
    draw.ellipse([50, 300, 250, 500], fill='yellow', outline='gold', width=3)
    
    # Purple rectangle
    draw.rectangle([300, 300, 500, 500], fill='purple', outline='indigo', width=3)
    
    # Orange triangle
    draw.polygon([(550, 300), (750, 300), (650, 500)], 
                 fill='orange', outline='darkorange')
    
    return img


def create_emotion_image(width=800, height=600):
    """Create image representing different emotions"""
    img = Image.new('RGB', (width, height))
    draw = ImageDraw.Draw(img)
    
    # Divide into emotion zones
    emotions = [
        ('happy', (255, 200, 0)),      # Yellow
        ('sad', (100, 100, 200)),      # Blue
        ('angry', (255, 50, 50)),      # Red
        ('peaceful', (100, 200, 150)), # Green
        ('excited', (255, 100, 200)),  # Pink
        ('calm', (150, 150, 255))      # Light blue
    ]
    
    zone_width = width // 3
    zone_height = height // 2
    
    for i, (emotion, color) in enumerate(emotions):
        x = (i % 3) * zone_width
        y = (i // 3) * zone_height
        
        draw.rectangle([x, y, x + zone_width, y + zone_height], fill=color)
        
        # Add text label
        draw.text((x + zone_width//2 - 30, y + zone_height//2), 
                 emotion, fill='white')
    
    return img


def main():
    """Create demo SIF files"""
    print("🎨 Creating Demo SIF Files...")
    print("="*50)
    
    creator = SIFCreator()
    
    # Create output directory
    os.makedirs('demo_output', exist_ok=True)
    
    # Demo 1: Gradient
    print("\n1️⃣  Creating gradient demo...")
    gradient_img = create_gradient_image()
    gradient_img.save('demo_output/gradient.png')
    sif_path = creator.create_from_image('demo_output/gradient.png', 
                                         'demo_output/gradient.sif')
    print(f"✅ Created: {sif_path}")
    
    # Demo 2: Geometric shapes
    print("\n2️⃣  Creating geometric shapes demo...")
    geometric_img = create_geometric_image()
    geometric_img.save('demo_output/geometric.png')
    sif_path = creator.create_from_image('demo_output/geometric.png',
                                         'demo_output/geometric.sif')
    print(f"✅ Created: {sif_path}")
    
    # Demo 3: Emotions
    print("\n3️⃣  Creating emotions demo...")
    emotion_img = create_emotion_image()
    emotion_img.save('demo_output/emotions.png')
    sif_path = creator.create_from_image('demo_output/emotions.png',
                                         'demo_output/emotions.sif')
    print(f"✅ Created: {sif_path}")
    
    print("\n" + "="*50)
    print("✅ All demo files created!")
    print("\nTo view:")
    print("  python core/sif_viewer_gui.py")
    print("\nOr command line:")
    print("  python core/sif_player.py demo_output/gradient.sif")
    print("="*50)


if __name__ == '__main__':
    main()

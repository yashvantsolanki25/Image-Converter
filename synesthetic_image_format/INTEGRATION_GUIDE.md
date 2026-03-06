# 🔗 Integration Guide - Adding SIF to ImageStudioPro

## How to Integrate Synesthetic Image Format into Main App

### Step 1: Add Menu Items

Edit `src/ui/main_window.py`:

```python
# Add to menu bar
sif_menu = menubar.addMenu("&Synesthetic")

create_sif_act = QAction("🎨 Create SIF from Current Image", self)
create_sif_act.triggered.connect(self.create_sif)
sif_menu.addAction(create_sif_act)

open_sif_act = QAction("🔊 Open SIF File", self)
open_sif_act.triggered.connect(self.open_sif)
sif_menu.addAction(open_sif_act)

sif_viewer_act = QAction("👁️ Launch SIF Viewer", self)
sif_viewer_act.triggered.connect(self.launch_sif_viewer)
sif_menu.addAction(sif_viewer_act)
```

### Step 2: Add Methods

```python
def create_sif(self):
    """Create SIF from current image"""
    if not self.document.layers:
        QMessageBox.warning(self, "Warning", "No image to convert")
        return
    
    # Get save path
    path, _ = QFileDialog.getSaveFileName(
        self, "Save SIF File", "", "SIF Files (*.sif)"
    )
    
    if path:
        try:
            # Save current image as temp
            temp_img = "temp_for_sif.png"
            img = self.document.flatten()
            img.save(temp_img)
            
            # Create SIF
            from synesthetic_image_format import SIFCreator
            creator = SIFCreator()
            sif_path = creator.create_from_image(temp_img, path)
            
            # Cleanup
            import os
            os.remove(temp_img)
            
            QMessageBox.information(
                self, "Success", 
                f"Created synesthetic image!\n\n{sif_path}\n\n"
                "Open in SIF Viewer to hear it!"
            )
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create SIF:\n{e}")

def open_sif(self):
    """Open SIF file in viewer"""
    path, _ = QFileDialog.getOpenFileName(
        self, "Open SIF File", "", "SIF Files (*.sif)"
    )
    
    if path:
        self.launch_sif_viewer(path)

def launch_sif_viewer(self, sif_path=None):
    """Launch SIF viewer"""
    import subprocess
    import sys
    
    cmd = [sys.executable, "synesthetic_image_format/core/sif_viewer_gui.py"]
    if sif_path:
        cmd.append(sif_path)
    
    subprocess.Popen(cmd)
```

### Step 3: Add to Requirements

Edit `requirements.txt`:

```txt
# Add these lines
scikit-learn>=1.3.0  # For SIF color analysis
```

### Step 4: Update Main README

Edit `README.md`:

```markdown
## 🎨🔊 Synesthetic Image Format

ImageStudioPro now supports the revolutionary **Synesthetic Image Format (SIF)**!

### What is SIF?
- Click on any part of an image to hear its sound
- Colors become audio frequencies
- AI understands and maps the image to audio
- True audio-visual synesthesia

### How to Use:
1. Open any image in ImageStudioPro
2. Go to **Synesthetic → Create SIF from Current Image**
3. Save the .sif file
4. Open in **Synesthetic → Launch SIF Viewer**
5. Click anywhere on the image to hear it!

See `synesthetic_image_format/README.md` for full documentation.
```

### Step 5: Test Integration

```bash
# 1. Start ImageStudioPro
python main.py

# 2. Open an image
# 3. Go to Synesthetic → Create SIF
# 4. Save as test.sif
# 5. Go to Synesthetic → Launch SIF Viewer
# 6. Click on image to hear sounds!
```

## Quick Integration (Copy-Paste)

Add this to `src/ui/main_window.py` in the `_setup_ui` method:

```python
# Synesthetic Image Format menu
sif_menu = menubar.addMenu("&Synesthetic")

create_sif_act = QAction("🎨 Create SIF from Current Image", self)
create_sif_act.triggered.connect(self.create_sif)
sif_menu.addAction(create_sif_act)

open_sif_act = QAction("🔊 Open SIF File", self)
open_sif_act.triggered.connect(self.open_sif)
sif_menu.addAction(open_sif_act)

sif_viewer_act = QAction("👁️ Launch SIF Viewer", self)
sif_viewer_act.triggered.connect(self.launch_sif_viewer)
sif_menu.addAction(sif_viewer_act)

sif_menu.addSeparator()

sif_info_act = QAction("ℹ️ About SIF Format", self)
sif_info_act.triggered.connect(self.show_sif_info)
sif_menu.addAction(sif_info_act)
```

And add these methods:

```python
def create_sif(self):
    """Create SIF from current image"""
    if not self.document.layers:
        QMessageBox.warning(self, "Warning", "No image to convert")
        return
    
    path, _ = QFileDialog.getSaveFileName(
        self, "Save SIF File", "", "SIF Files (*.sif)"
    )
    
    if path:
        try:
            temp_img = "temp_for_sif.png"
            img = self.document.flatten()
            img.save(temp_img)
            
            from synesthetic_image_format import SIFCreator
            creator = SIFCreator()
            sif_path = creator.create_from_image(temp_img, path)
            
            import os
            os.remove(temp_img)
            
            reply = QMessageBox.question(
                self, "Success", 
                f"Created synesthetic image!\n\n{sif_path}\n\n"
                "Open in SIF Viewer now?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            
            if reply == QMessageBox.StandardButton.Yes:
                self.launch_sif_viewer(sif_path)
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create SIF:\n{e}")

def open_sif(self):
    """Open SIF file in viewer"""
    path, _ = QFileDialog.getOpenFileName(
        self, "Open SIF File", "", "SIF Files (*.sif)"
    )
    
    if path:
        self.launch_sif_viewer(path)

def launch_sif_viewer(self, sif_path=None):
    """Launch SIF viewer"""
    import subprocess
    import sys
    
    viewer_path = "synesthetic_image_format/core/sif_viewer_gui.py"
    cmd = [sys.executable, viewer_path]
    if sif_path:
        cmd.append(sif_path)
    
    try:
        subprocess.Popen(cmd)
    except Exception as e:
        QMessageBox.critical(self, "Error", f"Failed to launch viewer:\n{e}")

def show_sif_info(self):
    """Show information about SIF format"""
    info = """
🎨🔊 Synesthetic Image Format (SIF)

The world's FIRST audio-visual image format!

✨ Features:
• Click on any part of an image to hear its sound
• Colors are converted to audio frequencies
• AI understands the image deeply
• Each area has unique audio characteristics
• Export audio compositions

🎯 Use Cases:
• Accessibility for blind users
• Multimedia art installations
• Therapy and meditation
• Multi-sensory education
• Interactive gaming

📚 Learn More:
See synesthetic_image_format/README.md for full documentation.

🚀 Try It:
1. Open any image
2. Synesthetic → Create SIF
3. Launch SIF Viewer
4. Click to hear!
    """
    
    QMessageBox.information(self, "About Synesthetic Image Format", info)
```

## Done!

Your ImageStudioPro now has the world's first synesthetic image format integrated!

Users can:
1. Create .sif files from any image
2. Open and interact with .sif files
3. Hear what images sound like
4. Export audio compositions

This is a UNIQUE feature that NO other image editor has!

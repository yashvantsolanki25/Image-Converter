#!/bin/bash

# Configuration
APP_NAME="ImageStudioPro"
VERSION="1.0"
MAINTAINER="Yashvant"
DESCRIPTION="Professional Image Converter and Resizer"

echo "🚀 Starting Build Process for $APP_NAME..."

# 1. Clean previous builds
rm -rf build dist pkg_linux
mkdir -p pkg_linux

# 2. Ensure dependencies are in the VENV
source venv/bin/activate
pip install pyinstaller pillow

# 3. Build the Standalone Binary using PyInstaller
echo "📦 Creating Standalone Binary..."
python3 -m PyInstaller --onefile --windowed --name "$APP_NAME" main.py

# ---------------------------------------------------------
# LINUX DEBIAN PACKAGE (.deb) - AMD64
# ---------------------------------------------------------
echo "🐧 Building Linux Debian Package..."

# Create Debian structure
mkdir -p pkg_linux/DEBIAN
mkdir -p pkg_linux/usr/bin
mkdir -p pkg_linux/usr/share/applications
mkdir -p pkg_linux/usr/share/icons/hicolor/512x512/apps

# Copy files
cp dist/$APP_NAME pkg_linux/usr/bin/
cp icon.png pkg_linux/usr/share/icons/hicolor/512x512/apps/imagestudiopro.png

# Create Control File
cat <<EOT > pkg_linux/DEBIAN/control
Package: imagestudiopro
Version: $VERSION
Section: utils
Priority: optional
Architecture: amd64
Maintainer: $MAINTAINER
Description: $DESCRIPTION
EOT

# Create Desktop Shortcut
cat <<EOT > pkg_linux/usr/share/applications/imagestudiopro.desktop
[Desktop Entry]
Name=$APP_NAME
Exec=/usr/bin/$APP_NAME
Icon=imagestudiopro
Type=Application
Categories=Graphics;
EOT

# Set Permissions and Build
chmod 755 pkg_linux/usr/bin/$APP_NAME
dpkg-deb --build pkg_linux "${APP_NAME}_${VERSION}_amd64.deb"

# ---------------------------------------------------------
# macOS NOTE
# ---------------------------------------------------------
echo "🍎 Note for macOS:"
echo "To build for macOS (ARM64/Intel), you must run PyInstaller on a Mac."
echo "Command: pyinstaller --onefile --windowed --icon=icon.icns main.py"

echo "✅ Build Process Complete! Check your folder for the .deb file."
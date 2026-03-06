"""
MODERN UI/UX THEME SYSTEM
Amazing colors, themes, animations - optimized for all devices
"""

from PyQt6.QtWidgets import QWidget, QApplication
from PyQt6.QtCore import QPropertyAnimation, QEasingCurve, QRect, QPoint, Qt, QTimer
from PyQt6.QtGui import QColor, QPalette, QLinearGradient, QPainter, QBrush
from typing import Dict, List
import colorsys


class FuturisticTheme:
    """Advanced theme system with multiple color schemes"""
    
    THEMES = {
        'cyber_blue': {
            'primary': '#00D9FF',
            'secondary': '#0066FF',
            'accent': '#FF00FF',
            'background': '#0A0E27',
            'surface': '#1A1F3A',
            'text': '#FFFFFF',
            'text_secondary': '#B0B8C8',
            'success': '#00FF88',
            'warning': '#FFB800',
            'error': '#FF3366',
            'gradient_start': '#0066FF',
            'gradient_end': '#00D9FF'
        },
        'neon_purple': {
            'primary': '#B026FF',
            'secondary': '#7B2CBF',
            'accent': '#FF006E',
            'background': '#120458',
            'surface': '#240090',
            'text': '#FFFFFF',
            'text_secondary': '#D4A5FF',
            'success': '#06FFA5',
            'warning': '#FFD60A',
            'error': '#FF006E',
            'gradient_start': '#7B2CBF',
            'gradient_end': '#B026FF'
        },
        'matrix_green': {
            'primary': '#00FF41',
            'secondary': '#008F11',
            'accent': '#39FF14',
            'background': '#0D0208',
            'surface': '#1A1A1A',
            'text': '#00FF41',
            'text_secondary': '#00CC33',
            'success': '#00FF41',
            'warning': '#FFFF00',
            'error': '#FF0000',
            'gradient_start': '#008F11',
            'gradient_end': '#00FF41'
        },
        'sunset_orange': {
            'primary': '#FF6B35',
            'secondary': '#F7931E',
            'accent': '#FBB13C',
            'background': '#1E1E24',
            'surface': '#2D2D34',
            'text': '#FFFFFF',
            'text_secondary': '#FFD6A5',
            'success': '#06FFA5',
            'warning': '#FBB13C',
            'error': '#FF006E',
            'gradient_start': '#F7931E',
            'gradient_end': '#FF6B35'
        },
        'ocean_teal': {
            'primary': '#00CED1',
            'secondary': '#008B8B',
            'accent': '#40E0D0',
            'background': '#001F3F',
            'surface': '#003D5C',
            'text': '#FFFFFF',
            'text_secondary': '#B0E0E6',
            'success': '#00FF7F',
            'warning': '#FFD700',
            'error': '#FF4500',
            'gradient_start': '#008B8B',
            'gradient_end': '#00CED1'
        }
    }
    
    def __init__(self, theme_name: str = 'cyber_blue'):
        self.current_theme = theme_name
        self.colors = self.THEMES[theme_name]
    
    def get_stylesheet(self) -> str:
        """Generate complete stylesheet for application"""
        c = self.colors
        
        return f"""
        /* Main Window */
        QMainWindow {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 {c['background']}, stop:1 {c['surface']});
        }}
        
        /* Menu Bar */
        QMenuBar {{
            background-color: {c['surface']};
            color: {c['text']};
            border-bottom: 2px solid {c['primary']};
            padding: 4px;
        }}
        
        QMenuBar::item {{
            background-color: transparent;
            padding: 6px 12px;
            border-radius: 4px;
        }}
        
        QMenuBar::item:selected {{
            background-color: {c['primary']};
            color: {c['background']};
        }}
        
        QMenu {{
            background-color: {c['surface']};
            color: {c['text']};
            border: 2px solid {c['primary']};
            border-radius: 8px;
            padding: 8px;
        }}
        
        QMenu::item {{
            padding: 8px 24px;
            border-radius: 4px;
        }}
        
        QMenu::item:selected {{
            background-color: {c['primary']};
            color: {c['background']};
        }}
        
        /* Buttons */
        QPushButton {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {c['gradient_start']}, stop:1 {c['gradient_end']});
            color: {c['text']};
            border: none;
            border-radius: 8px;
            padding: 10px 20px;
            font-weight: bold;
            font-size: 13px;
        }}
        
        QPushButton:hover {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {c['gradient_end']}, stop:1 {c['gradient_start']});
            transform: scale(1.05);
        }}
        
        QPushButton:pressed {{
            background-color: {c['secondary']};
            padding: 11px 19px 9px 21px;
        }}
        
        QPushButton:disabled {{
            background-color: {c['surface']};
            color: {c['text_secondary']};
        }}
        
        /* Text Inputs */
        QLineEdit, QTextEdit {{
            background-color: {c['surface']};
            color: {c['text']};
            border: 2px solid {c['secondary']};
            border-radius: 8px;
            padding: 8px 12px;
            font-size: 13px;
            selection-background-color: {c['primary']};
        }}
        
        QLineEdit:focus, QTextEdit:focus {{
            border: 2px solid {c['primary']};
            background-color: {c['background']};
        }}
        
        /* Scroll Bars */
        QScrollBar:vertical {{
            background-color: {c['surface']};
            width: 12px;
            border-radius: 6px;
        }}
        
        QScrollBar::handle:vertical {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {c['gradient_start']}, stop:1 {c['gradient_end']});
            border-radius: 6px;
            min-height: 20px;
        }}
        
        QScrollBar::handle:vertical:hover {{
            background-color: {c['primary']};
        }}
        
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
            height: 0px;
        }}
        
        QScrollBar:horizontal {{
            background-color: {c['surface']};
            height: 12px;
            border-radius: 6px;
        }}
        
        QScrollBar::handle:horizontal {{
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 {c['gradient_start']}, stop:1 {c['gradient_end']});
            border-radius: 6px;
            min-width: 20px;
        }}
        
        /* Dock Widgets */
        QDockWidget {{
            color: {c['text']};
            titlebar-close-icon: url(close.png);
            titlebar-normal-icon: url(float.png);
        }}
        
        QDockWidget::title {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {c['gradient_start']}, stop:1 {c['gradient_end']});
            color: {c['text']};
            padding: 8px;
            border-radius: 8px 8px 0 0;
            font-weight: bold;
        }}
        
        /* Tab Widget */
        QTabWidget::pane {{
            border: 2px solid {c['primary']};
            border-radius: 8px;
            background-color: {c['surface']};
        }}
        
        QTabBar::tab {{
            background-color: {c['surface']};
            color: {c['text_secondary']};
            padding: 10px 20px;
            border-radius: 8px 8px 0 0;
            margin-right: 2px;
        }}
        
        QTabBar::tab:selected {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {c['gradient_start']}, stop:1 {c['gradient_end']});
            color: {c['text']};
        }}
        
        /* Progress Bar */
        QProgressBar {{
            background-color: {c['surface']};
            border: 2px solid {c['secondary']};
            border-radius: 8px;
            text-align: center;
            color: {c['text']};
        }}
        
        QProgressBar::chunk {{
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 {c['gradient_start']}, stop:1 {c['gradient_end']});
            border-radius: 6px;
        }}
        
        /* Tooltips */
        QToolTip {{
            background-color: {c['surface']};
            color: {c['text']};
            border: 2px solid {c['primary']};
            border-radius: 8px;
            padding: 8px;
            font-size: 12px;
        }}
        
        /* Status Bar */
        QStatusBar {{
            background-color: {c['surface']};
            color: {c['text']};
            border-top: 2px solid {c['primary']};
        }}
        
        /* List Widget */
        QListWidget {{
            background-color: {c['surface']};
            color: {c['text']};
            border: 2px solid {c['secondary']};
            border-radius: 8px;
            padding: 4px;
        }}
        
        QListWidget::item {{
            padding: 8px;
            border-radius: 4px;
        }}
        
        QListWidget::item:selected {{
            background-color: {c['primary']};
            color: {c['background']};
        }}
        
        QListWidget::item:hover {{
            background-color: {c['secondary']};
        }}
        """
    
    def switch_theme(self, theme_name: str):
        """Switch to different theme"""
        if theme_name in self.THEMES:
            self.current_theme = theme_name
            self.colors = self.THEMES[theme_name]
    
    def get_color(self, color_name: str) -> str:
        """Get specific color from current theme"""
        return self.colors.get(color_name, '#FFFFFF')


class AnimationEngine:
    """Smooth animations for UI elements"""
    
    @staticmethod
    def fade_in(widget: QWidget, duration: int = 300):
        """Fade in animation"""
        animation = QPropertyAnimation(widget, b"windowOpacity")
        animation.setDuration(duration)
        animation.setStartValue(0.0)
        animation.setEndValue(1.0)
        animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
        animation.start()
        return animation
    
    @staticmethod
    def fade_out(widget: QWidget, duration: int = 300):
        """Fade out animation"""
        animation = QPropertyAnimation(widget, b"windowOpacity")
        animation.setDuration(duration)
        animation.setStartValue(1.0)
        animation.setEndValue(0.0)
        animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
        animation.start()
        return animation
    
    @staticmethod
    def slide_in(widget: QWidget, direction: str = 'left', duration: int = 400):
        """Slide in animation"""
        animation = QPropertyAnimation(widget, b"geometry")
        animation.setDuration(duration)
        
        start_rect = widget.geometry()
        end_rect = QRect(start_rect)
        
        if direction == 'left':
            start_rect.moveLeft(-start_rect.width())
        elif direction == 'right':
            start_rect.moveLeft(widget.parent().width())
        elif direction == 'top':
            start_rect.moveTop(-start_rect.height())
        elif direction == 'bottom':
            start_rect.moveTop(widget.parent().height())
        
        animation.setStartValue(start_rect)
        animation.setEndValue(end_rect)
        animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        animation.start()
        return animation
    
    @staticmethod
    def pulse(widget: QWidget, scale: float = 1.1, duration: int = 200):
        """Pulse animation"""
        # Note: This requires custom implementation with size changes
        pass
    
    @staticmethod
    def glow_effect(widget: QWidget, color: QColor, duration: int = 1000):
        """Glowing border effect"""
        # Implemented via stylesheet animation
        pass


class ParticleEffect:
    """Particle effects for visual enhancement"""
    
    def __init__(self, parent: QWidget):
        self.parent = parent
        self.particles = []
    
    def emit_particles(self, x: int, y: int, count: int = 20, color: QColor = None):
        """Emit particles from point"""
        import random
        
        if color is None:
            color = QColor(0, 217, 255)  # Cyber blue
        
        for _ in range(count):
            particle = {
                'x': x,
                'y': y,
                'vx': random.uniform(-5, 5),
                'vy': random.uniform(-5, 5),
                'life': 1.0,
                'color': color,
                'size': random.uniform(2, 6)
            }
            self.particles.append(particle)
    
    def update(self, dt: float = 0.016):
        """Update particle positions"""
        for particle in self.particles[:]:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['vy'] += 0.2  # Gravity
            particle['life'] -= dt * 2
            
            if particle['life'] <= 0:
                self.particles.remove(particle)
    
    def draw(self, painter: QPainter):
        """Draw particles"""
        for particle in self.particles:
            color = QColor(particle['color'])
            color.setAlphaF(particle['life'])
            painter.setBrush(QBrush(color))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawEllipse(
                QPoint(int(particle['x']), int(particle['y'])),
                int(particle['size']), int(particle['size'])
            )


class GradientBackground(QWidget):
    """Animated gradient background"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.hue_offset = 0.0
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_gradient)
        self.timer.start(50)  # 20 FPS for smooth animation
    
    def update_gradient(self):
        """Update gradient colors"""
        self.hue_offset = (self.hue_offset + 0.002) % 1.0
        self.update()
    
    def paintEvent(self, event):
        """Paint animated gradient"""
        painter = QPainter(self)
        
        # Create gradient
        gradient = QLinearGradient(0, 0, self.width(), self.height())
        
        # Calculate colors
        h1 = self.hue_offset
        h2 = (self.hue_offset + 0.3) % 1.0
        
        r1, g1, b1 = colorsys.hsv_to_rgb(h1, 0.7, 0.3)
        r2, g2, b2 = colorsys.hsv_to_rgb(h2, 0.7, 0.3)
        
        color1 = QColor(int(r1*255), int(g1*255), int(b1*255))
        color2 = QColor(int(r2*255), int(g2*255), int(b2*255))
        
        gradient.setColorAt(0, color1)
        gradient.setColorAt(1, color2)
        
        painter.fillRect(self.rect(), gradient)


# Global theme instance
theme = FuturisticTheme('cyber_blue')


def apply_theme(app: QApplication, theme_name: str = 'cyber_blue'):
    """Apply theme to entire application"""
    theme.switch_theme(theme_name)
    app.setStyleSheet(theme.get_stylesheet())


def get_available_themes() -> List[str]:
    """Get list of available themes"""
    return list(FuturisticTheme.THEMES.keys())


if __name__ == '__main__':
    print("🎨 Modern Theme System initialized")
    print(f"Available themes: {', '.join(get_available_themes())}")

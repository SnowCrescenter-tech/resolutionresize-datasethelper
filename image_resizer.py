# -*- coding: utf-8 -*-
"""
Image Resizer v3.0
A modern batch image processing tool with i18n support
Features: Resize, quality adjustment, format conversion, batch renaming
Design: Clean and modern, inspired by Apple/Google design language
"""

import sys
import os
import json
from pathlib import Path
from datetime import datetime
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSpinBox, QSlider, QComboBox,
    QFileDialog, QListWidget, QTextEdit, QProgressBar, QGroupBox,
    QCheckBox, QRadioButton, QButtonGroup, QMessageBox, QSplitter,
    QFrame, QGridLayout, QListWidgetItem, QAbstractItemView,
    QSizePolicy, QStackedWidget, QScrollArea, QToolButton, QMenu
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QSize, QPropertyAnimation, QEasingCurve, QSettings
from PyQt6.QtGui import QFont, QIcon, QPixmap, QPainter, QColor, QLinearGradient, QPalette, QAction
from PyQt6.QtSvg import QSvgRenderer
from PyQt6.QtCore import QByteArray
from PIL import Image


# ============ Internationalization ============
class I18n:
    """Internationalization support"""
    
    LANGUAGES = {
        'en': 'English',
        'zh': '中文'
    }
    
    TRANSLATIONS = {
        'en': {
            # App
            'app_title': 'Image Resizer',
            'app_subtitle': 'Batch resize and optimize your images',
            'version': 'v3.0',
            
            # File section
            'file_selection': 'File Selection',
            'add_files': 'Add Files',
            'add_folder': 'Add Folder',
            'clear_all': 'Clear All',
            'files_selected': '{} file(s) selected',
            'select_images': 'Select Images',
            'select_folder': 'Select Folder',
            'image_files': 'Image Files',
            'all_files': 'All Files',
            
            # Resize section
            'resize_settings': 'Resize Settings',
            'mode': 'Mode',
            'max_size': 'Max Size',
            'scale': 'Scale',
            'algorithm': 'Algorithm',
            'limit_long_edge': 'Limit Long Edge',
            'limit_short_edge': 'Limit Short Edge',
            'limit_width': 'Limit Width',
            'limit_height': 'Limit Height',
            'scale_percentage': 'Scale by Percentage',
            'lanczos_best': 'LANCZOS (Best)',
            
            # Output section
            'output_settings': 'Output Settings',
            'format': 'Format',
            'quality': 'Quality',
            'output_subfolder': 'Output to subfolder',
            'folder': 'Folder',
            'custom_output_dir': 'Custom output directory',
            'select_directory': 'Select directory...',
            'keep_original': 'Keep Original',
            
            # Rename section
            'rename_settings': 'Rename Settings',
            'keep_original_name': 'Keep Original',
            'add_prefix_suffix': 'Add Prefix/Suffix',
            'sequential_numbers': 'Sequential Numbers',
            'prefix': 'Prefix',
            'suffix': 'Suffix',
            'pattern': 'Pattern',
            'eg_prefix': 'e.g. resized_',
            'eg_suffix': 'e.g. _small',
            'eg_pattern': 'e.g. img_',
            
            # Log section
            'processing_log': 'Processing Log',
            
            # Action section
            'ready': 'Ready',
            'processing': 'Processing...',
            'completed': 'Completed',
            'stop': 'Stop',
            'start_processing': 'Start Processing',
            'processing_status': 'Processing {} / {}',
            
            # Messages
            'warning': 'Warning',
            'complete': 'Complete',
            'add_files_first': 'Please add image files first!',
            'dir_not_exist': 'Custom output directory does not exist!',
            'processing_complete': 'Processing complete!\n\nSucceeded: {}\nFailed: {}',
            'added_files': 'Added {} file(s)',
            'added_from_folder': 'Added {} file(s) from folder',
            'file_list_cleared': 'File list cleared',
            'starting_batch': 'Starting batch processing: {} files',
            'stopping': 'Stopping...',
            'cancelled': 'Processing cancelled by user',
            'succeeded_failed': 'Processing complete: {} succeeded, {} failed',
            
            # Settings
            'settings': 'Settings',
            'language': 'Language',
        },
        'zh': {
            # App
            'app_title': '图片批量处理工具',
            'app_subtitle': '批量调整图片尺寸和优化质量',
            'version': 'v3.0',
            
            # File section
            'file_selection': '文件选择',
            'add_files': '添加文件',
            'add_folder': '添加文件夹',
            'clear_all': '清空列表',
            'files_selected': '已选择 {} 个文件',
            'select_images': '选择图片',
            'select_folder': '选择文件夹',
            'image_files': '图片文件',
            'all_files': '所有文件',
            
            # Resize section
            'resize_settings': '尺寸设置',
            'mode': '模式',
            'max_size': '最大尺寸',
            'scale': '缩放比例',
            'algorithm': '采样算法',
            'limit_long_edge': '限制最长边',
            'limit_short_edge': '限制最短边',
            'limit_width': '限制宽度',
            'limit_height': '限制高度',
            'scale_percentage': '按百分比缩放',
            'lanczos_best': 'LANCZOS (最佳)',
            
            # Output section
            'output_settings': '输出设置',
            'format': '格式',
            'quality': '画质',
            'output_subfolder': '输出到子文件夹',
            'folder': '文件夹',
            'custom_output_dir': '自定义输出目录',
            'select_directory': '选择目录...',
            'keep_original': '保持原格式',
            
            # Rename section
            'rename_settings': '重命名设置',
            'keep_original_name': '保持原名',
            'add_prefix_suffix': '添加前后缀',
            'sequential_numbers': '顺序编号',
            'prefix': '前缀',
            'suffix': '后缀',
            'pattern': '命名模板',
            'eg_prefix': '例如: resized_',
            'eg_suffix': '例如: _small',
            'eg_pattern': '例如: img_',
            
            # Log section
            'processing_log': '处理日志',
            
            # Action section
            'ready': '就绪',
            'processing': '处理中...',
            'completed': '已完成',
            'stop': '停止',
            'start_processing': '开始处理',
            'processing_status': '正在处理 {} / {}',
            
            # Messages
            'warning': '警告',
            'complete': '完成',
            'add_files_first': '请先添加图片文件!',
            'dir_not_exist': '自定义输出目录不存在!',
            'processing_complete': '处理完成!\n\n成功: {}\n失败: {}',
            'added_files': '已添加 {} 个文件',
            'added_from_folder': '从文件夹添加了 {} 个文件',
            'file_list_cleared': '文件列表已清空',
            'starting_batch': '开始批量处理: {} 个文件',
            'stopping': '正在停止...',
            'cancelled': '用户取消了处理',
            'succeeded_failed': '处理完成: {} 成功, {} 失败',
            
            # Settings
            'settings': '设置',
            'language': '语言',
        }
    }
    
    def __init__(self):
        self.settings = QSettings('ImageResizer', 'Settings')
        self.current_lang = self.settings.value('language', 'en')
    
    def t(self, key):
        """Get translation for key"""
        return self.TRANSLATIONS.get(self.current_lang, {}).get(key, key)
    
    def set_language(self, lang):
        """Set current language"""
        if lang in self.LANGUAGES:
            self.current_lang = lang
            self.settings.setValue('language', lang)
            return True
        return False
    
    def get_language(self):
        """Get current language"""
        return self.current_lang


# Global i18n instance
i18n = I18n()


# ============ SVG Icons Definition ============
class Icons:
    """Embedded SVG icons for modern UI"""
    
    FOLDER = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <path d="M3 7V17C3 18.1046 3.89543 19 5 19H19C20.1046 19 21 18.1046 21 17V9C21 7.89543 20.1046 7 19 7H12L10 5H5C3.89543 5 3 5.89543 3 7Z"/>
    </svg>'''
    
    FILE = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <path d="M14 2H6C4.89543 2 4 2.89543 4 4V20C4 21.1046 4.89543 22 6 22H18C19.1046 22 20 21.1046 20 20V8L14 2Z"/>
        <path d="M14 2V8H20"/>
    </svg>'''
    
    IMAGE = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <rect x="3" y="3" width="18" height="18" rx="2"/>
        <circle cx="8.5" cy="8.5" r="1.5"/>
        <path d="M21 15L16 10L5 21"/>
    </svg>'''
    
    TRASH = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <path d="M3 6H21M19 6V20C19 21.1046 18.1046 22 17 22H7C5.89543 22 5 21.1046 5 20V6M8 6V4C8 2.89543 8.89543 2 10 2H14C15.1046 2 16 2.89543 16 4V6"/>
    </svg>'''
    
    PLAY = '''<svg viewBox="0 0 24 24" fill="currentColor">
        <path d="M8 5V19L19 12L8 5Z"/>
    </svg>'''
    
    STOP = '''<svg viewBox="0 0 24 24" fill="currentColor">
        <rect x="6" y="6" width="12" height="12" rx="1"/>
    </svg>'''
    
    RESIZE = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <path d="M15 3H21V9M9 21H3V15M21 3L14 10M3 21L10 14"/>
    </svg>'''
    
    SAVE = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <path d="M19 21H5C3.89543 21 3 20.1046 3 19V5C3 3.89543 3.89543 3 5 3H16L21 8V19C21 20.1046 20.1046 21 19 21Z"/>
        <path d="M17 21V13H7V21M7 3V8H15"/>
    </svg>'''
    
    EDIT = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <path d="M11 4H4C2.89543 4 2 4.89543 2 6V20C2 21.1046 2.89543 22 4 22H18C19.1046 22 20 21.1046 20 20V13"/>
        <path d="M18.5 2.5C19.3284 1.67157 20.6716 1.67157 21.5 2.5C22.3284 3.32843 22.3284 4.67157 21.5 5.5L12 15L8 16L9 12L18.5 2.5Z"/>
    </svg>'''
    
    LOG = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <path d="M14 2H6C4.89543 2 4 2.89543 4 4V20C4 21.1046 4.89543 22 6 22H18C19.1046 22 20 21.1046 20 20V8L14 2Z"/>
        <path d="M14 2V8H20M16 13H8M16 17H8M10 9H8"/>
    </svg>'''
    
    BROWSE = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <circle cx="11" cy="11" r="8"/>
        <path d="M21 21L16.65 16.65"/>
    </svg>'''
    
    SETTINGS = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <circle cx="12" cy="12" r="3"/>
        <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09a1.65 1.65 0 0 0-1-1.51 1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09a1.65 1.65 0 0 0 1.51-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33h.09a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82v.09a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/>
    </svg>'''
    
    GLOBE = '''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
        <circle cx="12" cy="12" r="10"/>
        <path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>
    </svg>'''


def svg_to_icon(svg_str, size=24, color="#333333"):
    """Convert SVG string to QIcon"""
    svg_str = svg_str.replace('currentColor', color)
    svg_bytes = QByteArray(svg_str.encode('utf-8'))
    renderer = QSvgRenderer(svg_bytes)
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    renderer.render(painter)
    painter.end()
    return QIcon(pixmap)


class ImageProcessThread(QThread):
    """Image processing thread"""
    progress = pyqtSignal(int, int)
    log = pyqtSignal(str, str)
    finished_signal = pyqtSignal(int, int)

    def __init__(self, files, settings, lang='en'):
        super().__init__()
        self.files = files
        self.settings = settings
        self.is_running = True
        self.lang = lang

    def run(self):
        success_count = 0
        fail_count = 0
        total = len(self.files)

        for index, file_path in enumerate(self.files):
            if not self.is_running:
                self.log.emit(i18n.t('cancelled'), "warning")
                break

            try:
                result = self.process_image(file_path, index)
                success_count += 1
                self.log.emit(f"[OK] {Path(file_path).name}", "success")
                self.log.emit(f"     {result}", "info")
            except Exception as e:
                fail_count += 1
                self.log.emit(f"[FAIL] {Path(file_path).name}", "error")
                self.log.emit(f"       Error: {str(e)}", "error")

            self.progress.emit(index + 1, total)

        self.finished_signal.emit(success_count, fail_count)

    def process_image(self, file_path, index):
        """Process single image"""
        settings = self.settings
        img = Image.open(file_path)
        original_size = img.size
        exif = img.info.get('exif', None)
        
        if img.mode in ('RGBA', 'P'):
            if settings['output_format'].upper() == 'JPEG':
                img = img.convert('RGB')
        
        new_size = self.calculate_new_size(img.size, settings)
        if new_size != img.size:
            resample = self.get_resample_method(settings['resample_method'])
            img = img.resize(new_size, resample)
        
        output_path = self.generate_output_path(file_path, index, settings)
        output_dir = Path(output_path).parent
        output_dir.mkdir(parents=True, exist_ok=True)
        
        save_kwargs = {}
        output_format = settings['output_format'].upper()
        
        if output_format == 'JPEG':
            save_kwargs['quality'] = settings['quality']
            save_kwargs['optimize'] = True
            if exif:
                save_kwargs['exif'] = exif
        elif output_format == 'PNG':
            save_kwargs['optimize'] = True
        elif output_format == 'WEBP':
            save_kwargs['quality'] = settings['quality']
            save_kwargs['method'] = 6
        
        img.save(output_path, format=output_format, **save_kwargs)
        return f"{original_size[0]}x{original_size[1]} -> {new_size[0]}x{new_size[1]}"

    def calculate_new_size(self, original_size, settings):
        """Calculate new dimensions"""
        width, height = original_size
        max_size = settings['max_size']
        resize_mode = settings['resize_mode']
        
        if resize_mode == 'max_long':
            if max(width, height) > max_size:
                if width > height:
                    new_width = max_size
                    new_height = int(height * max_size / width)
                else:
                    new_height = max_size
                    new_width = int(width * max_size / height)
                return (new_width, new_height)
        elif resize_mode == 'max_short':
            if min(width, height) > max_size:
                if width < height:
                    new_width = max_size
                    new_height = int(height * max_size / width)
                else:
                    new_height = max_size
                    new_width = int(width * max_size / height)
                return (new_width, new_height)
        elif resize_mode == 'max_width':
            if width > max_size:
                new_width = max_size
                new_height = int(height * max_size / width)
                return (new_width, new_height)
        elif resize_mode == 'max_height':
            if height > max_size:
                new_height = max_size
                new_width = int(width * max_size / height)
                return (new_width, new_height)
        elif resize_mode == 'percentage':
            scale = settings['scale_percent'] / 100.0
            new_width = int(width * scale)
            new_height = int(height * scale)
            return (max(1, new_width), max(1, new_height))
        
        return original_size

    def get_resample_method(self, method_name):
        """Get PIL resampling method"""
        methods = {
            'LANCZOS': Image.Resampling.LANCZOS,
            'BILINEAR': Image.Resampling.BILINEAR,
            'BICUBIC': Image.Resampling.BICUBIC,
            'NEAREST': Image.Resampling.NEAREST,
        }
        return methods.get(method_name, Image.Resampling.LANCZOS)

    def generate_output_path(self, file_path, index, settings):
        """Generate output file path"""
        file_path = Path(file_path)
        
        if settings['output_to_subfolder']:
            output_dir = file_path.parent / settings['subfolder_name']
        elif settings['custom_output_dir']:
            output_dir = Path(settings['custom_output_dir'])
        else:
            output_dir = file_path.parent
        
        original_name = file_path.stem
        
        if settings['rename_mode'] == 'keep':
            new_name = original_name
        elif settings['rename_mode'] == 'sequential':
            new_name = f"{settings['rename_pattern']}{index + 1:04d}"
        elif settings['rename_mode'] == 'prefix_suffix':
            new_name = f"{settings['prefix']}{original_name}{settings['suffix']}"
        else:
            new_name = original_name
        
        ext_map = {
            'JPEG': '.jpg',
            'PNG': '.png',
            'WEBP': '.webp',
            'KEEP': file_path.suffix.lower()
        }
        extension = ext_map.get(settings['output_format'].upper(), file_path.suffix)
        
        return output_dir / f"{new_name}{extension}"

    def stop(self):
        """Stop processing"""
        self.is_running = False


class ModernCard(QFrame):
    """Modern card component"""
    def __init__(self, title="", icon_svg=None, parent=None):
        super().__init__(parent)
        self.setObjectName("modernCard")
        self.title_label = None
        self.icon_label = None
        self.icon_svg = icon_svg
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 14)
        layout.setSpacing(8)
        
        if title:
            title_layout = QHBoxLayout()
            title_layout.setSpacing(6)
            
            if icon_svg:
                self.icon_label = QLabel()
                self.icon_label.setPixmap(svg_to_icon(icon_svg, 16, "#666666").pixmap(16, 16))
                title_layout.addWidget(self.icon_label)
            
            self.title_label = QLabel(title)
            self.title_label.setObjectName("cardTitle")
            title_layout.addWidget(self.title_label)
            title_layout.addStretch()
            
            layout.addLayout(title_layout)
            
            line = QFrame()
            line.setFrameShape(QFrame.Shape.HLine)
            line.setObjectName("cardDivider")
            layout.addWidget(line)
        
        self.content_layout = QVBoxLayout()
        self.content_layout.setSpacing(8)
        layout.addLayout(self.content_layout)
    
    def set_title(self, title):
        """Update card title"""
        if self.title_label:
            self.title_label.setText(title)
    
    def add_widget(self, widget):
        self.content_layout.addWidget(widget)
    
    def add_layout(self, layout):
        self.content_layout.addLayout(layout)


class ModernButton(QPushButton):
    """Modern styled button"""
    def __init__(self, text="", icon_svg=None, primary=False, parent=None):
        super().__init__(text, parent)
        self.primary = primary
        self.setObjectName("primaryButton" if primary else "secondaryButton")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        if icon_svg:
            self.setIcon(svg_to_icon(icon_svg, 18, "#ffffff" if primary else "#333333"))
            self.setIconSize(QSize(18, 18))


class ImageResizerApp(QMainWindow):
    """Main application window"""

    def __init__(self):
        super().__init__()
        self.files = []
        self.process_thread = None
        self.cards = {}  # Store card references for language updates
        self.labels = {}  # Store label references for language updates
        self.init_ui()

    def init_ui(self):
        """Initialize UI"""
        self.setWindowTitle(i18n.t('app_title'))
        self.setMinimumSize(950, 680)
        self.resize(1050, 720)

        central_widget = QWidget()
        central_widget.setObjectName("centralWidget")
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(12)
        main_layout.setContentsMargins(16, 12, 16, 12)

        main_layout.addWidget(self.create_header())

        splitter = QSplitter(Qt.Orientation.Vertical)
        splitter.setHandleWidth(1)
        main_layout.addWidget(splitter, stretch=1)

        settings_widget = QWidget()
        settings_layout = QVBoxLayout(settings_widget)
        settings_layout.setContentsMargins(0, 0, 0, 0)
        settings_layout.setSpacing(10)

        settings_layout.addWidget(self.create_file_section())

        settings_h_layout = QHBoxLayout()
        settings_h_layout.setSpacing(10)
        settings_h_layout.addWidget(self.create_resize_section(), stretch=1)
        settings_h_layout.addWidget(self.create_output_section(), stretch=1)
        settings_h_layout.addWidget(self.create_rename_section(), stretch=1)
        settings_layout.addLayout(settings_h_layout)

        splitter.addWidget(settings_widget)

        log_widget = QWidget()
        log_layout = QVBoxLayout(log_widget)
        log_layout.setContentsMargins(0, 0, 0, 0)
        log_layout.addWidget(self.create_log_section())
        splitter.addWidget(log_widget)

        splitter.setSizes([380, 200])

        main_layout.addWidget(self.create_action_section())

        self.apply_styles()

    def create_header(self):
        """Create header section"""
        header = QWidget()
        header.setObjectName("header")
        header.setFixedHeight(36)
        layout = QHBoxLayout(header)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        icon_label = QLabel()
        icon_label.setPixmap(svg_to_icon(Icons.IMAGE, 24, "#0071e3").pixmap(24, 24))
        layout.addWidget(icon_label)
        
        self.title_label = QLabel(i18n.t('app_title'))
        self.title_label.setObjectName("appTitle")
        layout.addWidget(self.title_label)
        
        self.subtitle_label = QLabel(" - " + i18n.t('app_subtitle'))
        self.subtitle_label.setObjectName("appSubtitle")
        layout.addWidget(self.subtitle_label)
        
        layout.addStretch()
        
        # Language selector button
        self.btn_language = QPushButton()
        self.btn_language.setIcon(svg_to_icon(Icons.GLOBE, 18, "#666666"))
        self.btn_language.setIconSize(QSize(18, 18))
        self.btn_language.setObjectName("iconButton")
        self.btn_language.setToolTip(i18n.t('language'))
        self.btn_language.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_language.setFixedSize(32, 32)
        
        # Create language menu
        lang_menu = QMenu(self)
        lang_menu.setObjectName("langMenu")
        for code, name in I18n.LANGUAGES.items():
            action = QAction(name, self)
            action.setData(code)
            action.triggered.connect(lambda checked, c=code: self.change_language(c))
            if code == i18n.get_language():
                action.setCheckable(True)
                action.setChecked(True)
            lang_menu.addAction(action)
        
        self.btn_language.setMenu(lang_menu)
        layout.addWidget(self.btn_language)
        
        version = QLabel(i18n.t('version'))
        version.setObjectName("versionLabel")
        layout.addWidget(version)
        
        return header

    def create_file_section(self):
        """Create file selection section"""
        self.card_file = ModernCard(i18n.t('file_selection'), Icons.FOLDER)
        self.cards['file'] = self.card_file

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(8)
        
        self.btn_add_files = ModernButton(i18n.t('add_files'), Icons.FILE)
        self.btn_add_files.clicked.connect(self.add_files)
        btn_layout.addWidget(self.btn_add_files)

        self.btn_add_folder = ModernButton(i18n.t('add_folder'), Icons.FOLDER)
        self.btn_add_folder.clicked.connect(self.add_folder)
        btn_layout.addWidget(self.btn_add_folder)

        self.btn_clear = ModernButton(i18n.t('clear_all'), Icons.TRASH)
        self.btn_clear.clicked.connect(self.clear_files)
        btn_layout.addWidget(self.btn_clear)

        btn_layout.addStretch()

        self.label_count = QLabel(i18n.t('files_selected').format(0))
        self.label_count.setObjectName("fileCountLabel")
        btn_layout.addWidget(self.label_count)

        self.card_file.add_layout(btn_layout)

        self.file_list = QListWidget()
        self.file_list.setMaximumHeight(70)
        self.file_list.setMinimumHeight(50)
        self.file_list.setSelectionMode(QListWidget.SelectionMode.ExtendedSelection)
        self.file_list.setObjectName("fileList")
        self.card_file.add_widget(self.file_list)

        return self.card_file

    def create_resize_section(self):
        """Create resize settings section"""
        self.card_resize = ModernCard(i18n.t('resize_settings'), Icons.RESIZE)
        self.cards['resize'] = self.card_resize

        mode_layout = QHBoxLayout()
        self.label_mode = QLabel(i18n.t('mode') + ":")
        self.label_mode.setMinimumWidth(60)
        mode_layout.addWidget(self.label_mode)
        self.combo_resize_mode = QComboBox()
        self.update_resize_mode_items()
        self.combo_resize_mode.currentIndexChanged.connect(self.on_resize_mode_changed)
        mode_layout.addWidget(self.combo_resize_mode, stretch=1)
        self.card_resize.add_layout(mode_layout)

        size_layout = QHBoxLayout()
        self.label_max_size = QLabel(i18n.t('max_size') + ":")
        self.label_max_size.setMinimumWidth(60)
        size_layout.addWidget(self.label_max_size)
        self.spin_max_size = QSpinBox()
        self.spin_max_size.setRange(1, 99999)
        self.spin_max_size.setValue(1920)
        self.spin_max_size.setSuffix(" px")
        size_layout.addWidget(self.spin_max_size, stretch=1)
        self.card_resize.add_layout(size_layout)

        scale_layout = QHBoxLayout()
        self.label_scale = QLabel(i18n.t('scale') + ":")
        self.label_scale.setMinimumWidth(60)
        scale_layout.addWidget(self.label_scale)
        self.spin_scale = QSpinBox()
        self.spin_scale.setRange(1, 500)
        self.spin_scale.setValue(50)
        self.spin_scale.setSuffix(" %")
        self.spin_scale.setEnabled(False)
        scale_layout.addWidget(self.spin_scale, stretch=1)
        self.card_resize.add_layout(scale_layout)

        resample_layout = QHBoxLayout()
        self.label_algorithm = QLabel(i18n.t('algorithm') + ":")
        self.label_algorithm.setMinimumWidth(60)
        resample_layout.addWidget(self.label_algorithm)
        self.combo_resample = QComboBox()
        self.combo_resample.addItems([i18n.t('lanczos_best'), "BICUBIC", "BILINEAR", "NEAREST"])
        resample_layout.addWidget(self.combo_resample, stretch=1)
        self.card_resize.add_layout(resample_layout)

        return self.card_resize

    def create_output_section(self):
        """Create output settings section"""
        self.card_output = ModernCard(i18n.t('output_settings'), Icons.SAVE)
        self.cards['output'] = self.card_output

        format_layout = QHBoxLayout()
        self.label_format = QLabel(i18n.t('format') + ":")
        self.label_format.setMinimumWidth(50)
        format_layout.addWidget(self.label_format)
        self.combo_format = QComboBox()
        self.update_format_items()
        format_layout.addWidget(self.combo_format, stretch=1)
        self.card_output.add_layout(format_layout)

        quality_layout = QHBoxLayout()
        self.label_quality_text = QLabel(i18n.t('quality') + ":")
        self.label_quality_text.setMinimumWidth(50)
        quality_layout.addWidget(self.label_quality_text)
        self.slider_quality = QSlider(Qt.Orientation.Horizontal)
        self.slider_quality.setRange(1, 100)
        self.slider_quality.setValue(85)
        self.slider_quality.valueChanged.connect(self.on_quality_changed)
        quality_layout.addWidget(self.slider_quality, stretch=1)
        self.label_quality = QLabel("85%")
        self.label_quality.setMinimumWidth(38)
        self.label_quality.setObjectName("qualityLabel")
        quality_layout.addWidget(self.label_quality)
        self.card_output.add_layout(quality_layout)

        self.check_subfolder = QCheckBox(i18n.t('output_subfolder'))
        self.check_subfolder.setChecked(True)
        self.check_subfolder.stateChanged.connect(self.on_output_option_changed)
        self.card_output.add_widget(self.check_subfolder)

        subfolder_layout = QHBoxLayout()
        self.label_folder = QLabel(i18n.t('folder') + ":")
        self.label_folder.setMinimumWidth(50)
        subfolder_layout.addWidget(self.label_folder)
        self.edit_subfolder = QLineEdit("output")
        subfolder_layout.addWidget(self.edit_subfolder, stretch=1)
        self.card_output.add_layout(subfolder_layout)

        self.check_custom_dir = QCheckBox(i18n.t('custom_output_dir'))
        self.check_custom_dir.stateChanged.connect(self.on_output_option_changed)
        self.card_output.add_widget(self.check_custom_dir)

        dir_layout = QHBoxLayout()
        self.edit_output_dir = QLineEdit()
        self.edit_output_dir.setEnabled(False)
        self.edit_output_dir.setPlaceholderText(i18n.t('select_directory'))
        dir_layout.addWidget(self.edit_output_dir, stretch=1)
        self.btn_browse_dir = ModernButton("", Icons.BROWSE)
        self.btn_browse_dir.setFixedSize(30, 30)
        self.btn_browse_dir.setEnabled(False)
        self.btn_browse_dir.clicked.connect(self.browse_output_dir)
        dir_layout.addWidget(self.btn_browse_dir)
        self.card_output.add_layout(dir_layout)

        return self.card_output

    def create_rename_section(self):
        """Create rename settings section"""
        self.card_rename = ModernCard(i18n.t('rename_settings'), Icons.EDIT)
        self.cards['rename'] = self.card_rename

        mode_layout = QHBoxLayout()
        self.label_rename_mode = QLabel(i18n.t('mode') + ":")
        self.label_rename_mode.setMinimumWidth(55)
        mode_layout.addWidget(self.label_rename_mode)
        self.combo_rename = QComboBox()
        self.update_rename_mode_items()
        self.combo_rename.currentIndexChanged.connect(self.on_rename_mode_changed)
        mode_layout.addWidget(self.combo_rename, stretch=1)
        self.card_rename.add_layout(mode_layout)

        prefix_layout = QHBoxLayout()
        self.label_prefix = QLabel(i18n.t('prefix') + ":")
        prefix_layout.addWidget(self.label_prefix)
        self.edit_prefix = QLineEdit()
        self.edit_prefix.setPlaceholderText(i18n.t('eg_prefix'))
        self.edit_prefix.setEnabled(False)
        prefix_layout.addWidget(self.edit_prefix, stretch=1)
        self.card_rename.add_layout(prefix_layout)

        suffix_layout = QHBoxLayout()
        self.label_suffix = QLabel(i18n.t('suffix') + ":")
        suffix_layout.addWidget(self.label_suffix)
        self.edit_suffix = QLineEdit()
        self.edit_suffix.setPlaceholderText(i18n.t('eg_suffix'))
        self.edit_suffix.setEnabled(False)
        suffix_layout.addWidget(self.edit_suffix, stretch=1)
        self.card_rename.add_layout(suffix_layout)

        pattern_layout = QHBoxLayout()
        self.label_pattern = QLabel(i18n.t('pattern') + ":")
        pattern_layout.addWidget(self.label_pattern)
        self.edit_pattern = QLineEdit("image_")
        self.edit_pattern.setPlaceholderText(i18n.t('eg_pattern'))
        self.edit_pattern.setEnabled(False)
        pattern_layout.addWidget(self.edit_pattern, stretch=1)
        self.card_rename.add_layout(pattern_layout)

        return self.card_rename

    def create_log_section(self):
        """Create log section"""
        self.card_log = ModernCard(i18n.t('processing_log'), Icons.LOG)
        self.cards['log'] = self.card_log

        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setObjectName("logText")
        self.log_text.setMinimumHeight(80)
        self.card_log.add_widget(self.log_text)

        return self.card_log

    def create_action_section(self):
        """Create action buttons section"""
        widget = QWidget()
        widget.setObjectName("actionBar")
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(0, 8, 0, 0)
        layout.setSpacing(12)

        progress_layout = QVBoxLayout()
        progress_layout.setSpacing(2)
        
        self.progress_label = QLabel(i18n.t('ready'))
        self.progress_label.setObjectName("progressLabel")
        progress_layout.addWidget(self.progress_label)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setObjectName("progressBar")
        progress_layout.addWidget(self.progress_bar)
        
        layout.addLayout(progress_layout, stretch=1)

        self.btn_stop = ModernButton(i18n.t('stop'), Icons.STOP)
        self.btn_stop.setMinimumWidth(80)
        self.btn_stop.setMinimumHeight(34)
        self.btn_stop.setEnabled(False)
        self.btn_stop.clicked.connect(self.stop_processing)
        layout.addWidget(self.btn_stop)

        self.btn_start = ModernButton(i18n.t('start_processing'), Icons.PLAY, primary=True)
        self.btn_start.setMinimumWidth(130)
        self.btn_start.setMinimumHeight(34)
        self.btn_start.clicked.connect(self.start_processing)
        layout.addWidget(self.btn_start)

        return widget

    def update_resize_mode_items(self):
        """Update resize mode combo items"""
        self.combo_resize_mode.clear()
        self.combo_resize_mode.addItems([
            i18n.t('limit_long_edge'),
            i18n.t('limit_short_edge'),
            i18n.t('limit_width'),
            i18n.t('limit_height'),
            i18n.t('scale_percentage')
        ])

    def update_format_items(self):
        """Update format combo items"""
        self.combo_format.clear()
        self.combo_format.addItems(["JPEG", "PNG", "WEBP", i18n.t('keep_original')])

    def update_rename_mode_items(self):
        """Update rename mode combo items"""
        self.combo_rename.clear()
        self.combo_rename.addItems([
            i18n.t('keep_original_name'),
            i18n.t('add_prefix_suffix'),
            i18n.t('sequential_numbers')
        ])

    def change_language(self, lang_code):
        """Change application language"""
        if i18n.set_language(lang_code):
            self.update_ui_texts()
            self.log_message(f"Language changed to {I18n.LANGUAGES[lang_code]}", "info")

    def update_ui_texts(self):
        """Update all UI texts after language change"""
        # Window title
        self.setWindowTitle(i18n.t('app_title'))
        
        # Header
        self.title_label.setText(i18n.t('app_title'))
        self.subtitle_label.setText(i18n.t('app_subtitle'))
        self.btn_language.setToolTip(i18n.t('language'))
        
        # Cards
        self.card_file.set_title(i18n.t('file_selection'))
        self.card_resize.set_title(i18n.t('resize_settings'))
        self.card_output.set_title(i18n.t('output_settings'))
        self.card_rename.set_title(i18n.t('rename_settings'))
        self.card_log.set_title(i18n.t('processing_log'))
        
        # Buttons
        self.btn_add_files.setText(i18n.t('add_files'))
        self.btn_add_folder.setText(i18n.t('add_folder'))
        self.btn_clear.setText(i18n.t('clear_all'))
        self.btn_stop.setText(i18n.t('stop'))
        self.btn_start.setText(i18n.t('start_processing'))
        
        # Labels
        self.label_mode.setText(i18n.t('mode') + ":")
        self.label_max_size.setText(i18n.t('max_size') + ":")
        self.label_scale.setText(i18n.t('scale') + ":")
        self.label_algorithm.setText(i18n.t('algorithm') + ":")
        self.label_format.setText(i18n.t('format') + ":")
        self.label_quality_text.setText(i18n.t('quality') + ":")
        self.label_folder.setText(i18n.t('folder') + ":")
        self.label_rename_mode.setText(i18n.t('mode') + ":")
        self.label_prefix.setText(i18n.t('prefix') + ":")
        self.label_suffix.setText(i18n.t('suffix') + ":")
        self.label_pattern.setText(i18n.t('pattern') + ":")
        self.progress_label.setText(i18n.t('ready'))
        
        # Checkboxes
        self.check_subfolder.setText(i18n.t('output_subfolder'))
        self.check_custom_dir.setText(i18n.t('custom_output_dir'))
        
        # Placeholders
        self.edit_output_dir.setPlaceholderText(i18n.t('select_directory'))
        self.edit_prefix.setPlaceholderText(i18n.t('eg_prefix'))
        self.edit_suffix.setPlaceholderText(i18n.t('eg_suffix'))
        self.edit_pattern.setPlaceholderText(i18n.t('eg_pattern'))
        
        # Combo boxes
        current_resize = self.combo_resize_mode.currentIndex()
        current_format = self.combo_format.currentIndex()
        current_rename = self.combo_rename.currentIndex()
        current_resample = self.combo_resample.currentIndex()
        
        self.update_resize_mode_items()
        self.update_format_items()
        self.update_rename_mode_items()
        
        self.combo_resize_mode.setCurrentIndex(current_resize)
        self.combo_format.setCurrentIndex(current_format)
        self.combo_rename.setCurrentIndex(current_rename)
        
        self.combo_resample.clear()
        self.combo_resample.addItems([i18n.t('lanczos_best'), "BICUBIC", "BILINEAR", "NEAREST"])
        self.combo_resample.setCurrentIndex(current_resample)
        
        # File count
        self.update_file_count()

    def apply_styles(self):
        """Apply modern styles"""
        self.setStyleSheet("""
            /* Main window background */
            #centralWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #f5f7fa, stop:1 #e4e8ec);
            }
            
            /* Title styles */
            #appTitle {
                font-size: 18px;
                font-weight: 600;
                color: #1d1d1f;
                letter-spacing: -0.3px;
            }
            
            #appSubtitle {
                font-size: 12px;
                color: #86868b;
            }
            
            #versionLabel {
                font-size: 11px;
                color: #86868b;
                background: #e8e8ed;
                padding: 3px 8px;
                border-radius: 8px;
            }
            
            /* Card styles */
            #modernCard {
                background: white;
                border: 1px solid #e5e5ea;
                border-radius: 10px;
            }
            
            #cardTitle {
                font-size: 13px;
                font-weight: 600;
                color: #1d1d1f;
            }
            
            #cardDivider {
                background: #e5e5ea;
                max-height: 1px;
            }
            
            /* Button styles */
            #primaryButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #0077ed, stop:1 #0071e3);
                color: white;
                border: none;
                padding: 6px 14px;
                border-radius: 6px;
                font-size: 12px;
                font-weight: 500;
            }
            
            #primaryButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #0081f1, stop:1 #007aef);
            }
            
            #primaryButton:pressed {
                background: #005bb5;
            }
            
            #primaryButton:disabled {
                background: #c7c7cc;
            }
            
            #secondaryButton {
                background: white;
                color: #1d1d1f;
                border: 1px solid #d2d2d7;
                padding: 6px 14px;
                border-radius: 6px;
                font-size: 12px;
                font-weight: 500;
            }
            
            #secondaryButton:hover {
                background: #f5f5f7;
                border-color: #c7c7cc;
            }
            
            #secondaryButton:pressed {
                background: #e8e8ed;
            }
            
            #secondaryButton:disabled {
                background: #f5f5f7;
                color: #c7c7cc;
            }
            
            /* Input styles */
            QLineEdit, QSpinBox, QComboBox {
                background: #f5f5f7;
                border: 1px solid transparent;
                border-radius: 6px;
                padding: 5px 10px;
                min-height: 18px;
                font-size: 13px;
                color: #1d1d1f;
                selection-background-color: #0071e3;
            }
            
            QLineEdit:focus, QSpinBox:focus, QComboBox:focus {
                background: white;
                border: 2px solid #0071e3;
            }
            
            QComboBox::drop-down {
                border: none;
                padding-right: 10px;
            }
            
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #86868b;
                margin-right: 8px;
            }
            
            QComboBox QAbstractItemView {
                background: white;
                border: 1px solid #d2d2d7;
                border-radius: 8px;
                padding: 4px;
                selection-background-color: #0071e3;
            }
            
            /* Slider styles */
            QSlider::groove:horizontal {
                background: #e5e5ea;
                height: 4px;
                border-radius: 2px;
            }
            
            QSlider::handle:horizontal {
                background: white;
                border: 1px solid #c7c7cc;
                width: 18px;
                height: 18px;
                margin: -8px 0;
                border-radius: 9px;
            }
            
            QSlider::handle:horizontal:hover {
                border-color: #0071e3;
            }
            
            QSlider::sub-page:horizontal {
                background: #0071e3;
                border-radius: 2px;
            }
            
            /* Checkbox styles */
            QCheckBox {
                font-size: 12px;
                color: #1d1d1f;
                spacing: 6px;
            }
            
            QCheckBox::indicator {
                width: 16px;
                height: 16px;
                border-radius: 4px;
                border: 1px solid #c7c7cc;
                background: white;
            }
            
            QCheckBox::indicator:checked {
                background: #0071e3;
                border-color: #0071e3;
            }
            
            QCheckBox::indicator:hover {
                border-color: #0071e3;
            }
            
            /* List styles */
            #fileList {
                background: #f5f5f7;
                border: 1px solid #e5e5ea;
                border-radius: 6px;
                padding: 2px;
                font-size: 11px;
            }
            
            #fileList::item {
                padding: 4px 8px;
                border-radius: 3px;
            }
            
            #fileList::item:selected {
                background: #0071e3;
                color: white;
            }
            
            #fileList::item:hover:!selected {
                background: #e8e8ed;
            }
            
            /* Log styles */
            #logText {
                background: #1d1d1f;
                color: #e5e5ea;
                border: none;
                border-radius: 6px;
                padding: 8px;
                font-family: 'SF Mono', 'Consolas', 'Monaco', monospace;
                font-size: 11px;
                line-height: 1.4;
            }
            
            /* File count label */
            #fileCountLabel {
                color: #86868b;
                font-size: 12px;
            }
            
            #qualityLabel {
                color: #0071e3;
                font-weight: 600;
                font-size: 12px;
            }
            
            /* Progress bar styles */
            #progressBar {
                background: #e5e5ea;
                border: none;
                border-radius: 3px;
                height: 6px;
            }
            
            #progressBar::chunk {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #34c759, stop:1 #30d158);
                border-radius: 3px;
            }
            
            #progressLabel {
                color: #86868b;
                font-size: 11px;
            }
            
            /* Label styles */
            QLabel {
                color: #1d1d1f;
                font-size: 12px;
            }
            
            /* Scrollbar styles */
            QScrollBar:vertical {
                background: transparent;
                width: 8px;
                border-radius: 4px;
            }
            
            QScrollBar::handle:vertical {
                background: #c7c7cc;
                border-radius: 4px;
                min-height: 30px;
            }
            
            QScrollBar::handle:vertical:hover {
                background: #86868b;
            }
            
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: transparent;
            }
            
            /* Splitter styles */
            QSplitter::handle {
                background: #e5e5ea;
            }
            
            /* Icon button styles */
            #iconButton {
                background: transparent;
                border: 1px solid transparent;
                border-radius: 8px;
                padding: 6px;
            }
            
            #iconButton:hover {
                background: #e8e8ed;
                border-color: #d2d2d7;
            }
            
            #iconButton::menu-indicator {
                image: none;
            }
            
            /* Language menu styles */
            #langMenu {
                background: white;
                border: 1px solid #d2d2d7;
                border-radius: 8px;
                padding: 4px;
            }
            
            #langMenu::item {
                padding: 8px 16px;
                border-radius: 4px;
            }
            
            #langMenu::item:selected {
                background: #0071e3;
                color: white;
            }
        """)

    # ============ Event Handlers ============

    def add_files(self):
        """Add files"""
        filter_str = f"{i18n.t('image_files')} (*.jpg *.jpeg *.png *.webp *.bmp *.gif *.tiff);;{i18n.t('all_files')} (*.*)"
        files, _ = QFileDialog.getOpenFileNames(
            self, i18n.t('select_images'), "", filter_str
        )
        if files:
            for f in files:
                if f not in self.files:
                    self.files.append(f)
                    self.file_list.addItem(Path(f).name)
            self.update_file_count()
            self.log_message(i18n.t('added_files').format(len(files)), "info")

    def add_folder(self):
        """Add folder"""
        folder = QFileDialog.getExistingDirectory(self, i18n.t('select_folder'))
        if folder:
            extensions = ('.jpg', '.jpeg', '.png', '.webp', '.bmp', '.gif', '.tiff')
            added = 0
            for f in Path(folder).iterdir():
                if f.is_file() and f.suffix.lower() in extensions:
                    file_path = str(f)
                    if file_path not in self.files:
                        self.files.append(file_path)
                        self.file_list.addItem(f.name)
                        added += 1
            self.update_file_count()
            self.log_message(i18n.t('added_from_folder').format(added), "info")

    def clear_files(self):
        """Clear file list"""
        self.files.clear()
        self.file_list.clear()
        self.update_file_count()
        self.log_message(i18n.t('file_list_cleared'), "info")

    def update_file_count(self):
        """Update file count"""
        count = len(self.files)
        self.label_count.setText(i18n.t('files_selected').format(count))

    def on_resize_mode_changed(self, index):
        """Resize mode changed"""
        is_percentage = index == 4
        self.spin_max_size.setEnabled(not is_percentage)
        self.spin_scale.setEnabled(is_percentage)

    def on_quality_changed(self, value):
        """Quality slider changed"""
        self.label_quality.setText(f"{value}%")

    def on_output_option_changed(self):
        """Output option changed"""
        if self.check_custom_dir.isChecked():
            self.check_subfolder.setChecked(False)
            self.edit_subfolder.setEnabled(False)
            self.edit_output_dir.setEnabled(True)
            self.btn_browse_dir.setEnabled(True)
        elif self.check_subfolder.isChecked():
            self.check_custom_dir.setChecked(False)
            self.edit_subfolder.setEnabled(True)
            self.edit_output_dir.setEnabled(False)
            self.btn_browse_dir.setEnabled(False)
        else:
            self.edit_subfolder.setEnabled(True)
            self.edit_output_dir.setEnabled(False)
            self.btn_browse_dir.setEnabled(False)

    def on_rename_mode_changed(self, index):
        """Rename mode changed"""
        self.edit_prefix.setEnabled(index == 1)
        self.edit_suffix.setEnabled(index == 1)
        self.edit_pattern.setEnabled(index == 2)

    def browse_output_dir(self):
        """Browse output directory"""
        folder = QFileDialog.getExistingDirectory(self, i18n.t('select_directory'))
        if folder:
            self.edit_output_dir.setText(folder)

    def log_message(self, message, msg_type="info"):
        """Add log message"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        prefix_map = {
            "info": "   ",
            "success": " + ",
            "error": " x ",
            "warning": " ! "
        }
        prefix = prefix_map.get(msg_type, "   ")
        
        color_map = {
            "info": "#e5e5ea",
            "success": "#34c759",
            "error": "#ff453a",
            "warning": "#ff9f0a"
        }
        color = color_map.get(msg_type, "#e5e5ea")
        
        formatted = f'<span style="color: #86868b">[{timestamp}]</span> <span style="color: {color}">{prefix}{message}</span>'
        
        self.log_text.append(formatted)
        scrollbar = self.log_text.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def get_settings(self):
        """Get current settings"""
        resize_modes = ['max_long', 'max_short', 'max_width', 'max_height', 'percentage']
        rename_modes = ['keep', 'prefix_suffix', 'sequential']
        resample_methods = ['LANCZOS', 'BICUBIC', 'BILINEAR', 'NEAREST']
        formats = ['JPEG', 'PNG', 'WEBP', 'KEEP']

        return {
            'resize_mode': resize_modes[self.combo_resize_mode.currentIndex()],
            'max_size': self.spin_max_size.value(),
            'scale_percent': self.spin_scale.value(),
            'resample_method': resample_methods[self.combo_resample.currentIndex()],
            'output_format': formats[self.combo_format.currentIndex()],
            'quality': self.slider_quality.value(),
            'output_to_subfolder': self.check_subfolder.isChecked(),
            'subfolder_name': self.edit_subfolder.text() or 'output',
            'custom_output_dir': self.edit_output_dir.text() if self.check_custom_dir.isChecked() else None,
            'rename_mode': rename_modes[self.combo_rename.currentIndex()],
            'prefix': self.edit_prefix.text(),
            'suffix': self.edit_suffix.text(),
            'rename_pattern': self.edit_pattern.text() or 'image_',
        }

    def start_processing(self):
        """Start processing"""
        if not self.files:
            QMessageBox.warning(self, i18n.t('warning'), i18n.t('add_files_first'))
            return

        settings = self.get_settings()
        
        if settings['custom_output_dir'] and not os.path.isdir(settings['custom_output_dir']):
            QMessageBox.warning(self, i18n.t('warning'), i18n.t('dir_not_exist'))
            return

        self.btn_start.setEnabled(False)
        self.btn_stop.setEnabled(True)
        self.progress_bar.setMaximum(len(self.files))
        self.progress_bar.setValue(0)
        self.progress_label.setText(i18n.t('processing'))

        self.log_text.append('<span style="color: #86868b">------------------------------------------------</span>')
        self.log_message(i18n.t('starting_batch').format(len(self.files)), "info")
        self.log_message(f"Mode: {self.combo_resize_mode.currentText()}", "info")
        self.log_message(f"Format: {self.combo_format.currentText()} @ {settings['quality']}%", "info")
        self.log_text.append('<span style="color: #86868b">------------------------------------------------</span>')

        self.process_thread = ImageProcessThread(self.files.copy(), settings, i18n.get_language())
        self.process_thread.progress.connect(self.on_progress)
        self.process_thread.log.connect(self.log_message)
        self.process_thread.finished_signal.connect(self.on_finished)
        self.process_thread.start()

    def stop_processing(self):
        """Stop processing"""
        if self.process_thread and self.process_thread.isRunning():
            self.process_thread.stop()
            self.log_message(i18n.t('stopping'), "warning")

    def on_progress(self, current, total):
        """Update progress"""
        self.progress_bar.setValue(current)
        self.progress_label.setText(i18n.t('processing_status').format(current, total))

    def on_finished(self, success, fail):
        """Processing finished"""
        self.btn_start.setEnabled(True)
        self.btn_stop.setEnabled(False)
        self.progress_label.setText(i18n.t('completed'))
        
        self.log_text.append('<span style="color: #86868b">------------------------------------------------</span>')
        self.log_message(i18n.t('succeeded_failed').format(success, fail), "success" if fail == 0 else "warning")
        self.log_text.append('<span style="color: #86868b">------------------------------------------------</span>')

        QMessageBox.information(
            self, i18n.t('complete'),
            i18n.t('processing_complete').format(success, fail)
        )


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    window = ImageResizerApp()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()

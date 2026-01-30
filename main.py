"""
键盘键位图编辑生成工具
作者：北域工作室
为Minecraft整合包作者提供
"""

import sys
import json
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QComboBox, 
                             QScrollArea, QFrame, QColorDialog, QFileDialog,
                             QSplitter, QDockWidget, QFormLayout, QLineEdit,
                             QSpinBox, QDoubleSpinBox, QFontDialog, QMessageBox,
                             QTabWidget)
from PyQt5.QtCore import Qt, pyqtSignal, QRect
from PyQt5.QtGui import QFont, QPainter, QColor, QPen, QPixmap, QImage
from PIL import Image, ImageDraw, ImageFont
from keyboard_layouts import KEYBOARD_LAYOUTS


class KeyButton(QFrame):
    """自定义键位按钮组件"""
    clicked = pyqtSignal(str)
    
    def __init__(self, key_data, config, parent=None):
        super().__init__(parent)
        self.key_data = key_data
        self.config = config
        self.is_placeholder = key_data.get('type') == 'placeholder'
        
        if not self.is_placeholder:
            self.setFrameStyle(QFrame.StyledPanel | QFrame.Raised)
        else:
            self.setFrameStyle(QFrame.NoFrame)
        
        self.setMouseTracking(True)
        self.custom_label = key_data.get('custom_label', '')
        self.function = key_data.get('function', '')
        self.custom_color = key_data.get('custom_color', None)
        self.custom_text_color = key_data.get('custom_text_color', None)
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # 如果是占位键位，不绘制任何内容
        if self.is_placeholder:
            return
        
        # 绘制键位背景
        if self.custom_color:
            color = QColor(self.custom_color)
        else:
            color = QColor(self.config.get('key_bg_color', '#f0f0f0'))
        
        painter.setBrush(color)
        painter.setPen(QPen(QColor(self.config.get('key_border_color', '#cccccc')), 
                           self.config.get('key_border_width', 2)))
        painter.drawRoundedRect(self.rect().adjusted(2, 2, -2, -2), 
                               self.config.get('key_radius', 5), 
                               self.config.get('key_radius', 5))
        
        # 绘制文本
        # 原键名称始终显示在第一行
        label = self.key_data['label']
        # 功能描述显示在第二行
        function = self.function if self.function else self.custom_label
        
        if self.custom_text_color:
            text_color = QColor(self.custom_text_color)
        else:
            text_color = QColor(self.config.get('key_text_color', '#333333'))
        
        painter.setPen(text_color)
        
        # 根据键位大小自适应计算字体大小
        rect = self.rect()
        base_font_size = min(rect.width(), rect.height()) // 3
        
        font = QFont()
        font.setFamily(self.config.get('font_family', 'Arial'))
        font.setBold(self.config.get('font_bold', False))
        painter.setFont(font)
        
        # 如果有功能描述，分两行显示
        if function:
            # 计算两行的位置
            font.setPointSize(base_font_size)
            painter.setFont(font)
            metrics = painter.fontMetrics()
            label_height = metrics.height()
            function_height = metrics.height()
            total_height = label_height + function_height + 4  # 4是行间距
            
            # 绘制键位名称（上方）
            label_rect = QRect(0, (rect.height() - total_height) // 2, rect.width(), label_height)
            painter.drawText(label_rect, Qt.AlignCenter, label)
            
            # 绘制功能描述（下方）
            function_rect = QRect(0, (rect.height() - total_height) // 2 + label_height + 4, 
                                  rect.width(), function_height)
            painter.drawText(function_rect, Qt.AlignCenter, function)
        else:
            # 没有功能描述，居中显示键位名称
            font.setPointSize(base_font_size)
            painter.setFont(font)
            painter.drawText(rect, Qt.AlignCenter, label)
        
    def mousePressEvent(self, event):
        if not self.is_placeholder:
            self.clicked.emit(self.key_data['code'])
        
    def update_config(self, config):
        self.config = config
        self.update()
        
    def set_custom_label(self, label):
        self.custom_label = label
        self.update()
        
    def set_function(self, function):
        self.function = function
        self.update()
        
    def set_custom_color(self, color):
        self.custom_color = color
        self.update()
        
    def set_custom_text_color(self, color):
        self.custom_text_color = color
        self.update()


class KeyboardWidget(QWidget):
    """键盘显示组件"""
    key_selected = pyqtSignal(str)
    
    def __init__(self, layout_type, config, parent=None):
        super().__init__(parent)
        self.layout_type = layout_type
        self.config = config
        self.layout_data = KEYBOARD_LAYOUTS[layout_type]
        self.key_buttons = {}
        self.custom_key_data = {}
        
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(self.config.get('key_spacing', 5))
        layout.setContentsMargins(10, 10, 10, 10)
        
        for row_data in self.layout_data['rows']:
            row_layout = QHBoxLayout()
            row_layout.setSpacing(self.config.get('key_spacing', 5))
            
            for key_data in row_data:
                key_button = KeyButton(key_data, self.config)
                key_button.clicked.connect(self.key_selected.emit)
                row_layout.addWidget(key_button)
                
                # 计算键位大小
                base_size = self.config.get('key_size', 50)
                width = int(base_size * key_data['width'])
                height = int(base_size * key_data['height'])
                key_button.setFixedSize(width, height)
                
                self.key_buttons[key_data['code']] = key_button
                
            row_layout.addStretch()
            layout.addLayout(row_layout)
            
        layout.addStretch()
        self.setLayout(layout)
        
    def update_config(self, config):
        self.config = config
        for button in self.key_buttons.values():
            button.update_config(config)
            
    def update_key(self, key_code, custom_data):
        """更新单个键位的自定义数据"""
        self.custom_key_data[key_code] = custom_data
        if key_code in self.key_buttons:
            button = self.key_buttons[key_code]
            button.key_data.update(custom_data)
            button.set_custom_label(custom_data.get('custom_label', ''))
            button.set_function(custom_data.get('function', ''))
            button.set_custom_color(custom_data.get('custom_color', None))
            button.set_custom_text_color(custom_data.get('custom_text_color', None))
            
    def get_custom_key_data(self):
        """获取所有自定义键位数据"""
        return self.custom_key_data


class ConfigPanel(QWidget):
    """配置面板"""
    config_changed = pyqtSignal(dict)
    
    def __init__(self, config, parent=None):
        super().__init__(parent)
        self.config = config
        self.setup_ui()
        
    def setup_ui(self):
        layout = QFormLayout()
        
        # 键位大小
        self.key_size = QSpinBox()
        self.key_size.setRange(30, 100)
        self.key_size.setValue(self.config.get('key_size', 50))
        self.key_size.valueChanged.connect(self.update_config)
        layout.addRow("键位大小:", self.key_size)
        
        # 键位间距
        self.key_spacing = QSpinBox()
        self.key_spacing.setRange(1, 20)
        self.key_spacing.setValue(self.config.get('key_spacing', 5))
        self.key_spacing.valueChanged.connect(self.update_config)
        layout.addRow("键位间距:", self.key_spacing)
        
        # 键位圆角
        self.key_radius = QSpinBox()
        self.key_radius.setRange(0, 20)
        self.key_radius.setValue(self.config.get('key_radius', 5))
        self.key_radius.valueChanged.connect(self.update_config)
        layout.addRow("键位圆角:", self.key_radius)
        
        # 键位边框宽度
        self.key_border_width = QSpinBox()
        self.key_border_width.setRange(0, 10)
        self.key_border_width.setValue(self.config.get('key_border_width', 2))
        self.key_border_width.valueChanged.connect(self.update_config)
        layout.addRow("边框宽度:", self.key_border_width)
        
        # 键位背景颜色
        self.key_bg_color = QPushButton()
        self.key_bg_color.setText(self.config.get('key_bg_color', '#f0f0f0'))
        self.key_bg_color.clicked.connect(self.choose_bg_color)
        layout.addRow("键位背景色:", self.key_bg_color)
        
        # 键位边框颜色
        self.key_border_color = QPushButton()
        self.key_border_color.setText(self.config.get('key_border_color', '#cccccc'))
        self.key_border_color.clicked.connect(self.choose_border_color)
        layout.addRow("键位边框色:", self.key_border_color)
        
        # 键位文本颜色
        self.key_text_color = QPushButton()
        self.key_text_color.setText(self.config.get('key_text_color', '#333333'))
        self.key_text_color.clicked.connect(self.choose_text_color)
        layout.addRow("键位文本色:", self.key_text_color)
        
        # 字体选择
        self.font_button = QPushButton("选择字体")
        self.font_button.clicked.connect(self.choose_font)
        layout.addRow("字体设置:", self.font_button)
        
        self.setLayout(layout)
        
    def update_config(self):
        self.config['key_size'] = self.key_size.value()
        self.config['key_spacing'] = self.key_spacing.value()
        self.config['key_radius'] = self.key_radius.value()
        self.config['key_border_width'] = self.key_border_width.value()
        self.config_changed.emit(self.config)
        
    def choose_bg_color(self):
        color = QColorDialog.getColor(QColor(self.config.get('key_bg_color', '#f0f0f0')), 
                                      self, "选择键位背景颜色")
        if color.isValid():
            self.config['key_bg_color'] = color.name()
            self.key_bg_color.setText(color.name())
            self.config_changed.emit(self.config)
            
    def choose_border_color(self):
        color = QColorDialog.getColor(QColor(self.config.get('key_border_color', '#cccccc')), 
                                      self, "选择键位边框颜色")
        if color.isValid():
            self.config['key_border_color'] = color.name()
            self.key_border_color.setText(color.name())
            self.config_changed.emit(self.config)
            
    def choose_text_color(self):
        color = QColorDialog.getColor(QColor(self.config.get('key_text_color', '#333333')), 
                                      self, "选择键位文本颜色")
        if color.isValid():
            self.config['key_text_color'] = color.name()
            self.key_text_color.setText(color.name())
            self.config_changed.emit(self.config)
            
    def choose_font(self):
        font, ok = QFontDialog.getFont(
            QFont(self.config.get('font_family', 'Arial'), 
                  self.config.get('font_size', 12)),
            self, "选择字体"
        )
        if ok:
            self.config['font_family'] = font.family()
            self.config['font_size'] = font.pointSize()
            self.config['font_bold'] = font.bold()
            self.config_changed.emit(self.config)


class KeyEditPanel(QWidget):
    """键位编辑面板"""
    key_updated = pyqtSignal(str, dict)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_key = None
        self.setup_ui()
        
    def setup_ui(self):
        main_layout = QVBoxLayout()
        form_layout = QFormLayout()
        
        self.key_label = QLabel("未选择键位")
        form_layout.addRow("当前键位:", self.key_label)
        
        # 自定义标签
        self.custom_label = QLineEdit()
        self.custom_label.setPlaceholderText("留空使用默认标签")
        self.custom_label.textChanged.connect(self.update_key_data)
        form_layout.addRow("自定义标签:", self.custom_label)
        
        # 功能描述
        self.function_label = QLineEdit()
        self.function_label.setPlaceholderText("例如：左探头")
        self.function_label.textChanged.connect(self.update_key_data)
        form_layout.addRow("功能描述:", self.function_label)
        
        # 键位颜色
        self.key_color = QPushButton("选择颜色")
        self.key_color.clicked.connect(self.choose_key_color)
        form_layout.addRow("键位颜色:", self.key_color)
        
        # 文本颜色
        self.text_color = QPushButton("选择颜色")
        self.text_color.clicked.connect(self.choose_text_color)
        form_layout.addRow("文本颜色:", self.text_color)
        
        # 重置按钮
        self.reset_button = QPushButton("重置此键位")
        self.reset_button.clicked.connect(self.reset_key)
        form_layout.addRow(self.reset_button)
        
        main_layout.addLayout(form_layout)
        main_layout.addStretch()
        self.setLayout(main_layout)
        self.setEnabled(False)
        
    def set_key(self, key_code, key_data):
        self.current_key = key_code
        self.key_label.setText(key_data['label'])
        self.custom_label.setText(key_data.get('custom_label', ''))
        self.function_label.setText(key_data.get('function', ''))
        self.setEnabled(True)
        
        if key_data.get('custom_color'):
            self.key_color.setText(key_data['custom_color'])
        else:
            self.key_color.setText("默认")
            
        if key_data.get('custom_text_color'):
            self.text_color.setText(key_data['custom_text_color'])
        else:
            self.text_color.setText("默认")
            
    def update_key_data(self):
        if self.current_key:
            data = {
                'custom_label': self.custom_label.text(),
                'function': self.function_label.text(),
            }
            if self.key_color.text() != "默认":
                data['custom_color'] = self.key_color.text()
            if self.text_color.text() != "默认":
                data['custom_text_color'] = self.text_color.text()
            self.key_updated.emit(self.current_key, data)
            
    def choose_key_color(self):
        color = QColorDialog.getColor(self, "选择键位颜色")
        if color.isValid():
            self.key_color.setText(color.name())
            self.update_key_data()
            
    def choose_text_color(self):
        color = QColorDialog.getColor(self, "选择文本颜色")
        if color.isValid():
            self.text_color.setText(color.name())
            self.update_key_data()
            
    def reset_key(self):
        if self.current_key:
            self.custom_label.clear()
            self.function_label.clear()
            self.key_color.setText("默认")
            self.text_color.setText("默认")
            self.update_key_data()


class MainWindow(QMainWindow):
    """主窗口"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("键盘键位图编辑生成工具 - 北域工作室")
        self.setGeometry(100, 100, 1400, 800)
        
        # 默认配置
        self.config = {
            'key_size': 50,
            'key_spacing': 5,
            'key_radius': 5,
            'key_border_width': 2,
            'key_bg_color': '#f0f0f0',
            'key_border_color': '#cccccc',
            'key_text_color': '#333333',
            'font_family': 'Arial',
            'font_size': 12,
            'font_bold': False,
        }
        
        self.current_layout = "104"
        self.setup_ui()
        
    def setup_ui(self):
        # 主部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        
        # 左侧面板
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        
        # 布局选择
        layout_select_layout = QHBoxLayout()
        layout_select_layout.addWidget(QLabel("键盘布局:"))
        self.layout_combo = QComboBox()
        self.layout_combo.addItems(["104键（标准全尺寸）", "96键（紧凑型）", "87键（TKL无小键盘）"])
        self.layout_combo.setCurrentIndex(0)
        self.layout_combo.currentIndexChanged.connect(self.change_layout)
        layout_select_layout.addWidget(self.layout_combo)
        layout_select_layout.addStretch()
        left_layout.addLayout(layout_select_layout)
        
        # 键盘显示区域
        from PyQt5.QtWidgets import QGraphicsView, QGraphicsScene
        
        self.graphics_scene = QGraphicsScene()
        self.graphics_view = QGraphicsView(self.graphics_scene)
        self.graphics_view.setRenderHint(QPainter.Antialiasing)
        self.graphics_view.setDragMode(QGraphicsView.ScrollHandDrag)
        self.graphics_view.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.graphics_view.setResizeAnchor(QGraphicsView.AnchorUnderMouse)
        self.graphics_view.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.graphics_view.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        self.keyboard_widget = KeyboardWidget(self.current_layout, self.config)
        self.keyboard_widget.key_selected.connect(self.on_key_selected)
        
        # 将键盘组件添加到场景中，并保存返回的proxy widget
        self.keyboard_proxy = self.graphics_scene.addWidget(self.keyboard_widget)
        
        # 自动缩放以适应视图
        self.graphics_view.fitInView(self.keyboard_proxy, Qt.KeepAspectRatio)
        
        left_layout.addWidget(self.graphics_view)
        
        # 导出按钮
        export_layout = QHBoxLayout()
        self.export_button = QPushButton("导出键位图")
        self.export_button.clicked.connect(self.export_image)
        export_layout.addWidget(self.export_button)
        export_layout.addStretch()
        left_layout.addLayout(export_layout)
        
        # 保存/加载按钮
        save_load_layout = QHBoxLayout()
        self.save_button = QPushButton("保存配置")
        self.save_button.clicked.connect(self.save_config)
        self.load_button = QPushButton("加载配置")
        self.load_button.clicked.connect(self.load_config)
        save_load_layout.addWidget(self.save_button)
        save_load_layout.addWidget(self.load_button)
        left_layout.addLayout(save_load_layout)
        
        main_layout.addWidget(left_panel, stretch=2)
        
        # 右侧选项卡
        self.tab_widget = QTabWidget()
        
        # 配置选项卡
        self.config_panel = ConfigPanel(self.config)
        self.config_panel.config_changed.connect(self.on_config_changed)
        self.tab_widget.addTab(self.config_panel, "全局配置")
        
        # 键位编辑选项卡
        self.key_edit_panel = KeyEditPanel()
        self.key_edit_panel.key_updated.connect(self.on_key_updated)
        self.tab_widget.addTab(self.key_edit_panel, "键位编辑")
        
        main_layout.addWidget(self.tab_widget, stretch=1)
        
    def change_layout(self, index):
        layout_types = ["104", "96", "87"]
        self.current_layout = layout_types[index]
        
        # 保存当前自定义数据（过滤掉占位键）
        old_data = {}
        for key_code, data in self.keyboard_widget.get_custom_key_data().items():
            # 跳过占位键
            if key_code.startswith('space_'):
                continue
            old_data[key_code] = data
        
        # 创建新的键盘组件
        new_keyboard = KeyboardWidget(self.current_layout, self.config)
        new_keyboard.key_selected.connect(self.on_key_selected)
        
        # 恢复自定义数据
        for key_code, data in old_data.items():
            new_keyboard.update_key(key_code, data)
        
        # 替换键盘组件
        if hasattr(self, 'keyboard_proxy'):
            self.graphics_scene.removeItem(self.keyboard_proxy)
        self.keyboard_proxy = self.graphics_scene.addWidget(new_keyboard)
        self.keyboard_widget.deleteLater()
        self.keyboard_widget = new_keyboard
        
        # 自动缩放以适应视图
        self.graphics_view.fitInView(self.keyboard_proxy, Qt.KeepAspectRatio)
        
    def on_config_changed(self, config):
        self.config = config
        self.keyboard_widget.update_config(config)
        
    def on_key_selected(self, key_code):
        key_data = self.keyboard_widget.key_buttons[key_code].key_data
        self.key_edit_panel.set_key(key_code, key_data)
        self.tab_widget.setCurrentIndex(1)
        
    def on_key_updated(self, key_code, data):
        self.keyboard_widget.update_key(key_code, data)
        
    def resizeEvent(self, event):
        """窗口大小改变时自动缩放键盘"""
        super().resizeEvent(event)
        if hasattr(self, 'graphics_view') and hasattr(self, 'keyboard_proxy'):
            self.graphics_view.fitInView(self.keyboard_proxy, Qt.KeepAspectRatio)
        
    def export_image(self):
        """导出键位图为图片"""
        # 创建PIL图像
        layout_data = KEYBOARD_LAYOUTS[self.current_layout]
        key_size = self.config['key_size']
        key_spacing = self.config['key_spacing']
        
        # 计算总尺寸
        max_width = 0
        total_height = 0
        for row in layout_data['rows']:
            row_width = sum(int(key_size * k['width']) + key_spacing for k in row) - key_spacing
            max_width = max(max_width, row_width)
            row_height = max(int(key_size * k['height']) for k in row)
            total_height += row_height + key_spacing
        total_height -= key_spacing
        
        # 添加边距
        margin = 20
        total_width = max_width + 2 * margin
        total_height += 2 * margin
        
        # 创建图像
        bg_color = self.config.get('key_bg_color', '#f0f0f0')
        image = Image.new('RGB', (total_width, total_height), bg_color)
        draw = ImageDraw.Draw(image)
        
        # 尝试加载字体
        font = None
        font_family = self.config.get('font_family', 'Arial')
        font_size = self.config.get('font_size', 12)
        
        # 尝试用户配置的字体
        try:
            font = ImageFont.truetype(font_family, font_size)
        except:
            # 尝试常见的中文字体
            chinese_fonts = [
                'msyh.ttc',  # 微软雅黑
                'simsun.ttc',  # 宋体
                'simhei.ttf',  # 黑体
                'simkai.ttf',  # 楷体
                'simfang.ttf',  # 仿宋
                'STHeiti',  # 华文黑体
                'STSong',  # 华文宋体
                'STKaiti',  # 华文楷体
                'STFangsong',  # 华文仿宋
            ]
            for chinese_font in chinese_fonts:
                try:
                    font = ImageFont.truetype(chinese_font, font_size)
                    break
                except:
                    continue
        
        if font is None:
            font = ImageFont.load_default()
        
        # 绘制键位
        y = margin
        for row in layout_data['rows']:
            x = margin
            for key_data in row:
                width = int(key_size * key_data['width'])
                height = int(key_size * key_data['height'])
                
                # 如果是占位键位，跳过绘制
                if key_data.get('type') == 'placeholder':
                    x += width + key_spacing
                    continue
                
                # 获取自定义数据
                custom_data = {}
                if key_data['code'] in self.keyboard_widget.custom_key_data:
                    custom_data = self.keyboard_widget.custom_key_data[key_data['code']]
                
                # 键位颜色
                fill_color = custom_data.get('custom_color', self.config.get('key_bg_color', '#f0f0f0'))
                border_color = self.config.get('key_border_color', '#cccccc')
                border_width = self.config.get('key_border_width', 2)
                radius = self.config.get('key_radius', 5)
                
                # 绘制圆角矩形
                draw.rounded_rectangle(
                    [x, y, x + width - 1, y + height - 1],
                    radius=radius,
                    fill=fill_color,
                    outline=border_color,
                    width=border_width
                )
                
                # 绘制文本
                # 原键名称始终显示在第一行
                label = key_data['label']
                # 功能描述显示在第二行（优先使用function，如果没有则使用custom_label）
                function = custom_data.get('function', custom_data.get('custom_label', ''))
                text_color = custom_data.get('custom_text_color', self.config.get('key_text_color', '#333333'))
                
                # 根据键位大小自适应计算字体大小
                key_font_size = max(min(width, height) // 3, 8)  # 最小8像素
                
                # 为当前键位创建合适的字体
                key_font = None
                try:
                    font_family = self.config.get('font_family', 'Arial')
                    key_font = ImageFont.truetype(font_family, key_font_size)
                except:
                    # 尝试常见的中文字体
                    chinese_fonts = [
                        'msyh.ttc',  # 微软雅黑
                        'simsun.ttc',  # 宋体
                        'simhei.ttf',  # 黑体
                        'simkai.ttf',  # 楷体
                        'simfang.ttf',  # 仿宋
                        'STHeiti',  # 华文黑体
                        'STSong',  # 华文宋体
                        'STKaiti',  # 华文楷体
                        'STFangsong',  # 华文仿宋
                    ]
                    for chinese_font in chinese_fonts:
                        try:
                            key_font = ImageFont.truetype(chinese_font, key_font_size)
                            break
                        except:
                            continue
                
                if key_font is None:
                    key_font = ImageFont.load_default()
                
                # 如果有功能描述，分两行显示
                if function:
                    # 计算两行的总高度
                    label_bbox = draw.textbbox((0, 0), label, font=key_font)
                    label_height = label_bbox[3] - label_bbox[1]
                    
                    function_bbox = draw.textbbox((0, 0), function, font=key_font)
                    function_height = function_bbox[3] - function_bbox[1]
                    
                    total_height = label_height + function_height + 4  # 4是行间距
                    
                    # 绘制键位名称（上方）
                    label_width = label_bbox[2] - label_bbox[0]
                    label_x = x + (width - label_width) // 2
                    label_y = y + (height - total_height) // 2
                    draw.text((label_x, label_y), label, fill=text_color, font=key_font)
                    
                    # 绘制功能描述（下方）
                    function_width = function_bbox[2] - function_bbox[0]
                    function_x = x + (width - function_width) // 2
                    function_y = y + (height - total_height) // 2 + label_height + 4
                    draw.text((function_x, function_y), function, fill=text_color, font=key_font)
                else:
                    # 没有功能描述，居中显示键位名称
                    bbox = draw.textbbox((0, 0), label, font=key_font)
                    text_width = bbox[2] - bbox[0]
                    text_height = bbox[3] - bbox[1]
                    text_x = x + (width - text_width) // 2
                    text_y = y + (height - text_height) // 2
                    
                    draw.text((text_x, text_y), label, fill=text_color, font=key_font)
                
                x += width + key_spacing
            y += height + key_spacing
        
        # 保存文件
        file_path, _ = QFileDialog.getSaveFileName(
            self, "保存键位图", "", "PNG图片 (*.png);;JPEG图片 (*.jpg);;所有文件 (*.*)"
        )
        
        if file_path:
            image.save(file_path)
            QMessageBox.information(self, "成功", f"键位图已保存到:\n{file_path}")
    
    def save_config(self):
        """保存配置到文件"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "保存配置", "", "JSON文件 (*.json);;所有文件 (*.*)"
        )
        
        if file_path:
            data = {
                'config': self.config,
                'layout_type': self.current_layout,
                'custom_key_data': self.keyboard_widget.get_custom_key_data()
            }
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            QMessageBox.information(self, "成功", f"配置已保存到:\n{file_path}")
    
    def load_config(self):
        """从文件加载配置"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "加载配置", "", "JSON文件 (*.json);;所有文件 (*.*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # 加载配置
                self.config = data.get('config', self.config)
                
                # 加载布局
                layout_type = data.get('layout_type', '104')
                layout_types = ["104", "96", "87"]
                if layout_type in layout_types:
                    self.layout_combo.setCurrentIndex(layout_types.index(layout_type))
                
                # 加载自定义键位数据
                custom_data = data.get('custom_key_data', {})
                for key_code, key_data in custom_data.items():
                    self.keyboard_widget.update_key(key_code, key_data)
                
                # 更新配置面板
                self.config_panel.config = self.config
                self.config_panel.key_size.setValue(self.config.get('key_size', 50))
                self.config_panel.key_spacing.setValue(self.config.get('key_spacing', 5))
                self.config_panel.key_radius.setValue(self.config.get('key_radius', 5))
                self.config_panel.key_border_width.setValue(self.config.get('key_border_width', 2))
                self.config_panel.key_bg_color.setText(self.config.get('key_bg_color', '#f0f0f0'))
                self.config_panel.key_border_color.setText(self.config.get('key_border_color', '#cccccc'))
                self.config_panel.key_text_color.setText(self.config.get('key_text_color', '#333333'))
                
                # 更新键盘显示
                self.keyboard_widget.update_config(self.config)
                
                QMessageBox.information(self, "成功", "配置已加载!")
                
            except Exception as e:
                QMessageBox.critical(self, "错误", f"加载配置失败:\n{str(e)}")


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
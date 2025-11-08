#!/usr/local/bin/python3
# -*- coding: utf-8 -*-

import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                               QWidget, QPushButton, QLabel, QFrame, QColorDialog,
                               QGridLayout, QSpinBox, QSlider)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QColor, QPalette, QFont


class ColorPickerDemo(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySide6 颜色选择器示例")
        self.setGeometry(100, 100, 800, 600)
        
        # 初始化当前颜色
        self.current_color = QColor(255, 0, 0)  # 默认为红色
        
        # 创建中央窗口部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 创建主布局
        main_layout = QVBoxLayout(central_widget)
        
        # 添加标题
        title_label = QLabel("PySide6 颜色选择器演示")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setFont(QFont("Arial", 16, QFont.Bold))
        main_layout.addWidget(title_label)
        
        # 添加当前颜色显示区域
        self.color_display = QFrame()
        self.color_display.setFrameStyle(QFrame.Box)
        self.color_display.setMinimumHeight(100)
        self.update_color_display()
        main_layout.addWidget(self.color_display)
        
        # 添加颜色信息标签
        self.color_info = QLabel()
        self.color_info.setAlignment(Qt.AlignCenter)
        self.update_color_info()
        main_layout.addWidget(self.color_info)
        
        # 添加按钮区域
        buttons_layout = QGridLayout()
        
        # 1. 基本颜色选择器
        basic_color_btn = QPushButton("基本颜色选择器")
        basic_color_btn.clicked.connect(self.show_basic_color_dialog)
        buttons_layout.addWidget(basic_color_btn, 0, 0)
        
        # 2. 自定义颜色选择器
        custom_color_btn = QPushButton("自定义颜色选择器")
        custom_color_btn.clicked.connect(self.show_custom_color_dialog)
        buttons_layout.addWidget(custom_color_btn, 0, 1)
        
        # 3. 获取颜色值
        get_color_btn = QPushButton("获取颜色值")
        get_color_btn.clicked.connect(self.get_color_value)
        buttons_layout.addWidget(get_color_btn, 1, 0)
        
        # 4. 设置初始颜色
        set_initial_color_btn = QPushButton("设置初始颜色")
        set_initial_color_btn.clicked.connect(self.set_initial_color)
        buttons_layout.addWidget(set_initial_color_btn, 1, 1)
        
        main_layout.addLayout(buttons_layout)
        
        # 添加RGB控制区域
        rgb_control_layout = QHBoxLayout()
        
        # 红色控制
        red_layout = QVBoxLayout()
        red_label = QLabel("红")
        red_label.setAlignment(Qt.AlignCenter)
        self.red_slider = QSlider(Qt.Horizontal)
        self.red_slider.setRange(0, 255)
        self.red_slider.setValue(self.current_color.red())
        self.red_slider.valueChanged.connect(self.update_color_from_sliders)
        self.red_spin = QSpinBox()
        self.red_spin.setRange(0, 255)
        self.red_spin.setValue(self.current_color.red())
        self.red_spin.valueChanged.connect(self.update_color_from_spinboxes)
        red_layout.addWidget(red_label)
        red_layout.addWidget(self.red_slider)
        red_layout.addWidget(self.red_spin)
        
        # 绿色控制
        green_layout = QVBoxLayout()
        green_label = QLabel("绿")
        green_label.setAlignment(Qt.AlignCenter)
        self.green_slider = QSlider(Qt.Horizontal)
        self.green_slider.setRange(0, 255)
        self.green_slider.setValue(self.current_color.green())
        self.green_slider.valueChanged.connect(self.update_color_from_sliders)
        self.green_spin = QSpinBox()
        self.green_spin.setRange(0, 255)
        self.green_spin.setValue(self.current_color.green())
        self.green_spin.valueChanged.connect(self.update_color_from_spinboxes)
        green_layout.addWidget(green_label)
        green_layout.addWidget(self.green_slider)
        green_layout.addWidget(self.green_spin)
        
        # 蓝色控制
        blue_layout = QVBoxLayout()
        blue_label = QLabel("蓝")
        blue_label.setAlignment(Qt.AlignCenter)
        self.blue_slider = QSlider(Qt.Horizontal)
        self.blue_slider.setRange(0, 255)
        self.blue_slider.setValue(self.current_color.blue())
        self.blue_slider.valueChanged.connect(self.update_color_from_sliders)
        self.blue_spin = QSpinBox()
        self.blue_spin.setRange(0, 255)
        self.blue_spin.setValue(self.current_color.blue())
        self.blue_spin.valueChanged.connect(self.update_color_from_spinboxes)
        blue_layout.addWidget(blue_label)
        blue_layout.addWidget(self.blue_slider)
        blue_layout.addWidget(self.blue_spin)
        
        rgb_control_layout.addLayout(red_layout)
        rgb_control_layout.addLayout(green_layout)
        rgb_control_layout.addLayout(blue_layout)
        
        main_layout.addLayout(rgb_control_layout)
        
        # 添加状态标签
        self.status_label = QLabel("请选择一个颜色")
        self.status_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.status_label)

    def update_color_display(self):
        """更新颜色显示区域"""
        palette = self.color_display.palette()
        palette.setColor(QPalette.Window, self.current_color)
        self.color_display.setAutoFillBackground(True)
        self.color_display.setPalette(palette)

    def update_color_info(self):
        """更新颜色信息标签"""
        rgb = f"RGB: ({self.current_color.red()}, {self.current_color.green()}, {self.current_color.blue()})"
        hex_color = self.current_color.name()
        self.color_info.setText(f"当前颜色: {rgb} | HEX: {hex_color}")

    def show_basic_color_dialog(self):
        """显示基本颜色选择器"""
        color = QColorDialog.getColor()
        if color.isValid():
            self.current_color = color
            self.update_color_display()
            self.update_color_info()
            self.update_sliders_and_spinboxes()
            self.status_label.setText(f"已选择颜色: {color.name()}")

    def show_custom_color_dialog(self):
        """显示自定义颜色选择器"""
        color_dialog = QColorDialog(self.current_color)
        color_dialog.setOption(QColorDialog.ShowAlphaChannel, True)
        color_dialog.setWindowTitle("自定义颜色选择器")
        
        if color_dialog.exec() == QColorDialog.Accepted:
            self.current_color = color_dialog.selectedColor()
            self.update_color_display()
            self.update_color_info()
            self.update_sliders_and_spinboxes()
            self.status_label.setText(f"已选择颜色: {self.current_color.name()}")

    def get_color_value(self):
        """获取颜色值"""
        color = QColorDialog.getColor(self.current_color, self, "选择颜色")
        if color.isValid():
            self.current_color = color
            self.update_color_display()
            self.update_color_info()
            self.update_sliders_and_spinboxes()
            self.status_label.setText(f"已选择颜色: {color.name()}")

    def set_initial_color(self):
        """设置初始颜色"""
        color = QColorDialog.getColor(QColor(0, 128, 255), self, "选择初始颜色")
        if color.isValid():
            self.current_color = color
            self.update_color_display()
            self.update_color_info()
            self.update_sliders_and_spinboxes()
            self.status_label.setText(f"已设置初始颜色: {color.name()}")

    def update_sliders_and_spinboxes(self):
        """更新滑块和微调框的值"""
        self.red_slider.setValue(self.current_color.red())
        self.green_slider.setValue(self.current_color.green())
        self.blue_slider.setValue(self.current_color.blue())
        
        self.red_spin.setValue(self.current_color.red())
        self.green_spin.setValue(self.current_color.green())
        self.blue_spin.setValue(self.current_color.blue())

    def update_color_from_sliders(self):
        """根据滑块更新颜色"""
        r = self.red_slider.value()
        g = self.green_slider.value()
        b = self.blue_slider.value()
        
        self.current_color = QColor(r, g, b)
        self.update_color_display()
        self.update_color_info()
        
        # 同步更新微调框
        self.red_spin.setValue(r)
        self.green_spin.setValue(g)
        self.blue_spin.setValue(b)
        
        self.status_label.setText(f"通过滑块设置颜色: RGB({r}, {g}, {b})")

    def update_color_from_spinboxes(self):
        """根据微调框更新颜色"""
        r = self.red_spin.value()
        g = self.green_spin.value()
        b = self.blue_spin.value()
        
        self.current_color = QColor(r, g, b)
        self.update_color_display()
        self.update_color_info()
        
        # 同步更新滑块
        self.red_slider.setValue(r)
        self.green_slider.setValue(g)
        self.blue_slider.setValue(b)
        
        self.status_label.setText(f"通过微调框设置颜色: RGB({r}, {g}, {b})")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # 设置应用程序样式
    app.setStyle("Fusion")
    
    window = ColorPickerDemo()
    window.show()
    
    sys.exit(app.exec())
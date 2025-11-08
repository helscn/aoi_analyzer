#!/usr/local/bin/python3
# -*- coding: utf-8 -*-

from ui.PlotWindow_ui import Ui_MainWindow
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QFileDialog, QHeaderView,QTableWidgetItem
import pyqtgraph as pg
import numpy as np
import openpyxl

class PlotWindow(QMainWindow):
    def __init__(self,parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("背钻AOI数据分析")
        self.ui.plot.setAspectLocked(ratio=1)
        self.ui.actionOpen.triggered.connect(self.test)

    def open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "打开文件", "", "Excel Files (*.xlsx)")
        if file_path:
            pass


    def load_total_file(self,file_path):


    def test(self):
        # 假设已有数据：X, Y, dX, dY 都是形状为(n,)的NumPy数组
        # 示例：生成1000个随机点及其偏差
        n = 5000
        X = np.random.normal(scale=3,size=n)
        Y = np.random.normal(scale=3,size=n)
        dX = np.random.normal(scale=0.1, size=n)  # 偏差量相对小一些
        dY = np.random.normal(scale=0.1, size=n)
        scatter = pg.ScatterPlotItem(size=5, pen=pg.mkPen(None), brush=pg.mkBrush(255, 255, 255, 200))
        scatter.setData(X, Y)
        self.ui.plot.addItem(scatter)

        # for x, y, dx, dy in zip(X, Y, dX, dY):
        #     line = pg.PlotDataItem([x, x+dx], [y, y+dy], pen=pg.mkPen(color=(0, 255, 0), width=2))
        #     p.addItem(line)

        line_item = pg.PlotDataItem(pen=pg.mkPen((255, 255, 255, 100), width=2))
        # for x, y, dx, dy in zip(X, Y, dX, dY):
        #     lines.extend([x, y, x+dx, y+dy])  # 注意这里的 extend 方法

        biasX = np.empty(2 * n)
        biasY = np.empty(2 * n)
        biasX[0::2] = X
        biasX[1::2] = X+dX
        biasY[0::2] = Y
        biasY[1::2] = Y+dY

        line_item.setData(biasX,biasY, connect='pairs')
        self.ui.plot.addItem(line_item)


        # 自动调整视图以显示所有内容
        self.ui.plot.autoRange()


if __name__ == '__main__':
    app = QApplication([])
    win = PlotWindow()
    win.show()
    app.exec()

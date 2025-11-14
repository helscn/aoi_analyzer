#!/usr/local/bin/python3
# -*- coding: utf-8 -*-

from ui.PlotWindow_ui import Ui_MainWindow
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QFileDialog, QHeaderView
from PySide6.QtCore import Qt, QAbstractTableModel, QModelIndex
import pyqtgraph as pg
import numpy as np
import openpyxl
import math
import os
from dataclasses import dataclass



class PlotWindow(QMainWindow):
    def __init__(self,parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("背钻AOI数据分析")
        self.data=[]
        self.defects={}

        # 设置图表显示对象
        self.ui.plot.setAspectLocked(ratio=1)
        self.scatterPlot=pg.ScatterPlotItem(pen=pg.mkPen(None))
        self.biasPlot=pg.PlotDataItem(pen=pg.mkPen('#FFFFFF88', width=2))
        self.defectPlot=pg.ScatterPlotItem(pen=pg.mkPen(None))
        self.activeToolPlot=pg.ScatterPlotItem(pen=pg.mkPen(None))
        self.vLine = pg.InfiniteLine(angle=90, movable=False, pen=pg.mkPen('#FF000099'))
        self.hLine = pg.InfiniteLine(angle=0, movable=False, pen=pg.mkPen('#FF000099'))
        self.ui.plot.addItem(self.scatterPlot)
        self.ui.plot.addItem(self.biasPlot)
        self.ui.plot.addItem(self.defectPlot)
        self.ui.plot.addItem(self.activeToolPlot)
        self.ui.plot.addItem(self.vLine, ignoreBounds=True)
        self.ui.plot.addItem(self.hLine, ignoreBounds=True)
        self.vLine.hide()
        self.hLine.hide()

        # 设置图表图层显示顺序
        self.scatterPlot.setZValue(1)
        self.biasPlot.setZValue(2)
        self.activeToolPlot.setZValue(3)
        self.defectPlot.setZValue(4)

        # 设置表格表头
        self.toolTableHeaders=['刀号','钻深','偏孔数','整体偏移']
        tableModel=ToolOffsetTableModel([],self.toolTableHeaders)
        self.ui.toolOffsetView.setModel(tableModel)
        self.ui.toolOffsetView.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.init_signal()

        self.config={
            'AllHolesFileFormat':{
                'toolNo': {'pattern':'刀号', 'type': 'str'},
                'toolDepth': {'pattern':'孔深', 'type': 'float', 'scale':1},
                'drlPosX': {'pattern':'钻带坐标X', 'type': 'str'},
                'drlPosY': {'pattern':'钻带坐标Y', 'type': 'str'},
                'specDrlSize': {'pattern':'标准内圆半径', 'type': 'float', 'scale':0.0254*2},
                'specBdSize': {'pattern':'标准外圆半径', 'type': 'float', 'scale':0.0254*2},
                'measDrlSize': {'pattern':'内圆半径', 'type': 'float', 'scale':0.0254*2},
                'measBdSize': {'pattern':'外圆半径', 'type': 'float', 'scale':0.0254*2},
                'measBias': {'pattern':'偏心值', 'type': 'float', 'scale':1},
                'measMinRing': {'pattern':'最小孔环', 'type': 'float', 'scale':1},
                'measDrlBiasX': {'pattern':'通孔X偏差', 'type': 'float', 'scale':1},
                'measDrlBiasY': {'pattern':'通孔Y偏差', 'type': 'float', 'scale':1},
                'measBdBiasX': {'pattern':'背钻X偏差', 'type': 'float', 'scale':1},
                'measBdBiasY': {'pattern':'背钻Y偏差', 'type': 'float', 'scale':1}
            },
            'DefectFileFormat':{
                'defectType': {'pattern':'缺陷类型', 'type': 'str'},
                'drlPosX': {'pattern':'钻带坐标X', 'type': 'str'},
                'drlPosY': {'pattern':'钻带坐标Y', 'type': 'str'},
            },
            'PlotConfig':{
                'color':{
                    'Normal': '#FFFFFFFF',
                    'Active': "#FF66FF88",
                    'Defect': '#FF0000FF'
                },
                'size':{
                    'Normal': 5,
                    'Active': 8,
                    'Defect': 5
                },
                'defects':{
                    'defectHoleOffset':'偏心',
                    'defectLackDrl':'漏通孔',
                    'defectLackBd':'漏背钻',
                    'defectDrlSize':'通孔孔径超差',
                    'defectBdSize':'背钻孔径超差',
                    'defectMinRing':'最小孔环'
                }
            }
        }


    def init_signal(self):
        self.ui.actionOpen.triggered.connect(self.open_file)
        self.ui.defectHoleOffset.stateChanged.connect(self.refresh_defect_plot)
        self.ui.defectLackDrl.stateChanged.connect(self.refresh_defect_plot)
        self.ui.defectLackBd.stateChanged.connect(self.refresh_defect_plot)
        self.ui.defectDrlSize.stateChanged.connect(self.refresh_defect_plot)
        self.ui.defectBdSize.stateChanged.connect(self.refresh_defect_plot)
        self.ui.defectMinRing.stateChanged.connect(self.refresh_defect_plot)
        self.ui.biasType.currentTextChanged.connect(self.refresh_bias_plot)
        self.scatterPlot.sigClicked.connect(self.on_point_clicked)
        self.defectPlot.sigClicked.connect(self.on_point_clicked)
        self.activeToolPlot.sigClicked.connect(self.on_point_clicked)
        self.ui.toolOffsetView.doubleClicked.connect(self.on_table_double_clicked)

    def open_file(self):
        defect_file_path, _ = QFileDialog.getOpenFileName(self, "打开文件", "", "Excel Files (缺陷数据*.xlsx)")
        if defect_file_path:
            dir=os.path.dirname(defect_file_path)
            total_file_path=os.path.join(dir,'整板孔数据.xlsx')
            if os.path.isfile(total_file_path):
                self.load_total_hole_file(total_file_path)
            else:
                QMessageBox.critical(self, "错误", "没有找到【整板孔数据.xlsx】文件！")
                return
            self.load_defect_file(defect_file_path)            
            self.show_plot()
            self.ui.statusbar.showMessage("已导入扫描数据：{}".format(defect_file_path))

    def on_point_clicked(self, plot, points):
        if points.any():
            point=points[-1].data()
            self.ui.toolNo.setText(point.toolNo)
            self.ui.toolDepth.setText("{:.3f}".format(point.toolDepth))
            self.ui.drlPosX.setText("{:.3f}".format(point.x))
            self.ui.drlPosY.setText("{:.3f}".format(point.y))
            self.ui.specDrlSize.setText("{:.3f}".format(point.specDrlSize))
            self.ui.specBdSize.setText("{:.3f}".format(point.specBdSize))
            self.ui.measDrlSize.setText("{:.3f}".format(point.measDrlSize))
            self.ui.measBdSize.setText("{:.3f}".format(point.measBdSize))
            self.ui.measBias.setText("{:.3f} mil".format(point.measBias))
            self.ui.measMinRing.setText("{:.3f} mil".format(point.measMinRing))
            self.ui.measDrlBiasX.setText("{:.3f} mil".format(point.measDrlBiasX))
            self.ui.measDrlBiasY.setText("{:.3f} mil".format(point.measDrlBiasY))
            self.ui.measBdBiasX.setText("{:.3f} mil".format(point.measBdBiasX))
            self.ui.measBdBiasY.setText("{:.3f} mil".format(point.measBdBiasY))
            self.ui.measBdDrlBiasX.setText("{:.3f} mil".format(point.measBdBiasX-point.measDrlBiasX))
            self.ui.measBdDrlBiasY.setText("{:.3f} mil".format(point.measBdBiasY-point.measDrlBiasY))
            self.ui.defectType.setText(point.defectType)
            self.vLine.setPos(point.x)
            self.hLine.setPos(point.y)
            self.vLine.show()
            self.hLine.show()

            toolNo=point.toolNo
            currentToolPoints=[]
            for point in self.data:
                if point.toolNo==toolNo:
                    currentToolPoints.append(point)
            data=PlotItemData(currentToolPoints,color=self.config['PlotConfig']['color']['Active'],size=self.config['PlotConfig']['size']['Active'])
            self.activeToolPlot.setData(data)

    def on_table_double_clicked(self,index):
        row = index.row()
        model = self.ui.toolOffsetView.model()
        tool_col_indexl=model.index(row, 0)
        toolNo=model.data(tool_col_indexl, Qt.DisplayRole)
        currentToolPoints=[]
        for point in self.data:
            if point.toolNo==toolNo:
                currentToolPoints.append(point)
        data=PlotItemData(currentToolPoints,color=self.config['PlotConfig']['color']['Active'],size=self.config['PlotConfig']['size']['Active'])
        self.activeToolPlot.setData(data)

    def _get_defect_data(self, row, column_config):
        # 根据行数据获取DefectData对象
        data={}
        for key,item in column_config.items():
            v=str(row[item['idx']-1]).strip()
            if item['type']=='int':
                value = int(v)
            elif item['type']=='float':
                value = float(v)
            else:
                value = v    
            if 'scale' in item:
                value = value * item['scale']
            data[key]=value
        data['x'] = parsePos(data['drlPosX'], leadingZero=True, length=3)
        data['y'] = parsePos(data['drlPosY'], leadingZero=True, length=3)
        if data['toolDepth']<0.001:
            data['measBias']=0.0
            data['measDrlBiasX']=0.0
            data['measDrlBiasY']=0.0
            data['measBdBiasX']=0.0
            data['measBdBiasY']=0.0
        return DefectData(**data)

    def load_defect_file(self,file_path):
        # 重置缺陷文件列索引
        column_config = self.config['DefectFileFormat'].copy()
        for key in column_config.keys():
            column_config[key]['idx'] = -1

        # 重置缺陷数据
        defectsPos={}
        self.defects={}
        for key in self.config['PlotConfig']['defects'].keys():
            self.defects[key]=[]

        # 读取标题栏的列索引
        max_column=1
        wb = openpyxl.load_workbook(filename=file_path, read_only=True)
        
        try:
            ws = wb.active
            for col_idx, cell in enumerate(ws[1], 1):
                for key,item in column_config.items():
                    if str(cell.value).startswith(item['pattern']):
                        column_config[key]['idx']=col_idx
                        if col_idx>max_column:
                            max_column=col_idx

            # 未读取到标题栏索引时退出
            for key,item in column_config.items():
                if item['idx']==-1:
                    QMessageBox.critical(self, "错误", "缺陷数据文件中没有找到【{}】数据列！".format(key))
                    return {}
                
            # 读取缺陷数据
            for row in ws.iter_rows(min_row=2,max_col=max_column,values_only=True):
                drlPosX=str(row[column_config['drlPosX']['idx']-1]).strip()
                drlPosY=str(row[column_config['drlPosY']['idx']-1]).strip()
                defectType=str(row[column_config['defectType']['idx']-1]).strip()
                if defectType:
                    drlPos='{},{}'.format(drlPosX,drlPosY)
                    defectsPos[drlPos]=defectType
        except Exception as e:
            QMessageBox.critical(self, "错误", "读取缺陷数据文时出现错误！\n{}".format(e))
        finally:
            wb.close()

        # 将缺陷数据保存到 data 中
        for point in self.data:
            drlPos='{},{}'.format(point.drlPosX,point.drlPosY)
            if drlPos in defectsPos:
                # 匹配到缺陷点的坐标
                defectType=defectsPos[drlPos]
                point.defectType=defectType
                for key,pattern in self.config['PlotConfig']['defects'].items():
                    if defectType.startswith(pattern):
                        # 需要显示的缺陷点
                        self.defects[key].append(point)
                        break
        return self.defects
    def load_total_hole_file(self,file_path):
        # 读取整板孔数据
        column_config = self.config['AllHolesFileFormat'].copy()
        for key in column_config.keys():
            column_config[key]['idx'] = -1

        # 读取标题栏索引
        self.data=[]
        max_column=1
        wb = openpyxl.load_workbook(filename=file_path, read_only=True)
        try:
            ws = wb.active
            for col_idx, cell in enumerate(ws[1], 1):
                for key,item in column_config.items():
                    if str(cell.value).startswith(item['pattern']):
                        column_config[key]['idx']=col_idx
                        if col_idx>max_column:
                            max_column=col_idx

            # 未读取到标题栏索引时退出
            for key,item in column_config.items():
                if item['idx']==-1:
                    QMessageBox.critical(self, "错误", "数据文件中没有找到【{}】数据列！".format(key))
                    return self.data
                
            for row in ws.iter_rows(min_row=2,max_col=max_column,values_only=True):
                toolNo=str(row[column_config['toolNo']['idx']-1]).strip()
                if toolNo:
                    self.data.append(self._get_defect_data(row,column_config))
        except Exception as e:
            QMessageBox.critical(self, "错误", "读取整板孔数据文件出现错误！\n{}".format(e))
        finally:
            wb.close()
        return self.data
        
    def refrest_bias_stat(self):
        # 分析偏孔类型及偏移量
        stat={
            'statDrlOffset':0,
            'statBdOffset':0,
            'statOffsetX':0.0,
            'statOffsetY':0.0,
            'statScaleX':0.0,
            'statScaleY':0.0
        }
        if ('defectHoleOffset' not in self.defects) or len(self.data)==0:
            return stat
        
        # 计算钻孔导致的偏心以及背钻导致的偏心数量
        for point in self.defects['defectHoleOffset']:
            biasDrl=math.sqrt(point.measDrlBiasX**2+point.measDrlBiasY**2)
            biasBd=math.sqrt(point.measBdBiasX**2+point.measBdBiasY**2)
            if biasDrl>biasBd:
                stat['statDrlOffset']+=1
            elif biasDrl<biasBd:
                stat['statBdOffset']+=1

        # 计算偏移量的线性拟合方程系数获取斜率及截距
        X=[]
        Y=[]
        BiasX=[]
        BiasY=[]
        minX=None
        maxX=None
        minY=None
        maxY=None
        Tools=[]
        ToolDepth={}
        ToolBiasX={}
        ToolBiasY={}
        ToolOffsetCount={}
        ToolCount={}
        for point in self.data:
            if point.toolDepth>0 and (not point.defectType.startswith('漏')):
                toolNo=point.toolNo
                X.append(point.x)
                Y.append(point.y)
                measBiasX=point.measBdBiasX-point.measDrlBiasX
                measBiasY=point.measBdBiasY-point.measDrlBiasY
                BiasX.append(measBiasX)
                BiasY.append(measBiasY)
                if toolNo not in Tools:
                    Tools.append(toolNo)
                    ToolDepth[toolNo]=point.toolDepth
                    ToolBiasX[toolNo]=measBiasX
                    ToolBiasY[toolNo]=measBiasY
                    ToolCount[toolNo]=1
                    ToolOffsetCount[toolNo]=0
                else:
                    ToolBiasX[toolNo]+=measBiasX
                    ToolBiasY[toolNo]+=measBiasY
                    ToolCount[toolNo]+=1
                if point.defectType.startswith('偏'):
                    ToolOffsetCount[toolNo]+=1
            if minX is None or point.x<minX:
                minX=point.x
            if maxX is None or point.x>maxX:
                maxX=point.x
            if minY is None or point.y<minY:
                minY=point.y
            if maxY is None or point.y>maxY:
                maxY=point.y

        # 根据偏差量进行线性方程拟合
        coeffX = np.polyfit(X,BiasX,1)
        coeffY = np.polyfit(Y,BiasY,1)
        stat['statScaleX']=coeffX[0]*0.0254*1000
        stat['statScaleY']=coeffY[0]*0.0254*1000
        stat['statOffsetX']=(minX+maxX)/2*coeffX[0]+coeffX[1]
        stat['statOffsetY']=(minY+maxY)/2*coeffY[0]+coeffY[1]
        self.ui.statDrlOffset.setText(str(stat['statDrlOffset']))
        self.ui.statBdOffset.setText(str(stat['statBdOffset']))
        self.ui.statOffsetX.setText("{:.3f} mil".format(stat['statOffsetX']))
        self.ui.statOffsetY.setText("{:.3f} mil".format(stat['statOffsetY']))
        self.ui.statScaleX.setText("{:.3f} ‰".format(stat['statScaleX']))
        self.ui.statScaleY.setText("{:.3f} ‰".format(stat['statScaleY']))

        # 分别统计每把刀的偏差量
        toolsBiasStat=[]
        for toolNo in Tools:
            toolBiasX=ToolBiasX[toolNo]/ToolCount[toolNo]
            toolBiasY=ToolBiasY[toolNo]/ToolCount[toolNo]
            toolsBiasStat.append([
                toolNo,
                "{:.3f}".format(ToolDepth[toolNo]),
                "{} / {}".format(ToolOffsetCount[toolNo],ToolCount[toolNo]),
                "{:.3f} mil".format(math.sqrt(toolBiasX**2+toolBiasY**2))
            ])

        toolTableModel=ToolOffsetTableModel(toolsBiasStat,self.toolTableHeaders)
        self.ui.toolOffsetView.setModel(toolTableModel)


    def show_plot(self):
        self.clear_plot()
        self.refresh_scatter_plot()
        self.refresh_bias_plot(self.ui.biasType.currentText())
        self.refresh_defect_plot()
        self.ui.plot.autoRange()
        self.refrest_bias_stat()

    def clear_plot(self):
        self.vLine.hide()
        self.hLine.hide()
        self.scatterPlot.clear()
        self.biasPlot.clear()
        self.activeToolPlot.clear()
        self.defectPlot.clear()
        self.ui.statDrlOffset.setText('')
        self.ui.statBdOffset.setText('')
        self.ui.statOffsetX.setText('')
        self.ui.statOffsetY.setText('')
        self.ui.statScaleX.setText('')
        self.ui.statScaleY.setText('')
        self.ui.toolNo.setText('')
        self.ui.toolDepth.setText('')
        self.ui.drlPosX.setText('')
        self.ui.drlPosY.setText('')
        self.ui.specDrlSize.setText('')
        self.ui.specBdSize.setText('')
        self.ui.measDrlSize.setText('')
        self.ui.measBdSize.setText('')
        self.ui.measBias.setText('')
        self.ui.measMinRing.setText('')
        self.ui.measDrlBiasX.setText('')
        self.ui.measDrlBiasY.setText('')
        self.ui.measBdBiasX.setText('')
        self.ui.measBdBiasY.setText('')
        self.ui.measBdDrlBiasX.setText('')
        self.ui.measBdDrlBiasY.setText('')
        self.ui.defectType.setText('')
        for key,text in self.config['PlotConfig']['defects'].items():
            checkBox=getattr(self.ui,key)
            checkBox.setText(text)
        tableModel=ToolOffsetTableModel([],self.toolTableHeaders)
        self.ui.toolOffsetView.setModel(tableModel)

    def refresh_scatter_plot(self):
        data=PlotItemData(self.data,color=self.config['PlotConfig']['color']['Normal'],size=self.config['PlotConfig']['size']['Normal'])
        self.scatterPlot.setData(data)
        
    def refresh_defect_plot(self):
        defectPoints=[]
        for key,points in self.defects.items():
            checkBox=getattr(self.ui,key)
            if key in self.config['PlotConfig']['defects']:
                # 在复选框文本中增加缺陷点数量
                defectType=self.config['PlotConfig']['defects'][key]
                checkBox.setText('{}({})'.format(defectType,len(points)))
            if checkBox.isChecked():
                for point in points:
                    defectPoints.append(point)
        data=PlotItemData(defectPoints,color=self.config['PlotConfig']['color']['Defect'],size=self.config['PlotConfig']['size']['Defect'])
        self.defectPlot.setData(data)

    def refresh_bias_plot(self,biasType='背钻-通孔偏差'):
        scale=1
        if biasType=='通孔偏差':
            biasX=np.fromiter((val for point in self.data for val in (point.x,point.x+point.measDrlBiasX*scale)), dtype=float)
            biasY=np.fromiter((val for point in self.data for val in (point.y,point.y+point.measDrlBiasY*scale)), dtype=float)
        elif biasType=='背钻偏差':
            biasX=np.fromiter((val for point in self.data for val in (point.x,point.x+point.measBdBiasX*scale)), dtype=float)
            biasY=np.fromiter((val for point in self.data for val in (point.y,point.y+point.measBdBiasY*scale)), dtype=float)
        elif biasType=='背钻-通孔偏差':
            biasX=np.fromiter((val for point in self.data for val in (point.x,point.x+(point.measBdBiasX-point.measDrlBiasX)*scale)), dtype=float)
            biasY=np.fromiter((val for point in self.data for val in (point.y,point.y+(point.measBdBiasY-point.measDrlBiasY)*scale)), dtype=float)
        else:
            QMessageBox.critical(self, "错误", "不支持的偏差线类型！")
            return
        self.biasPlot.setData(biasX,biasY, connect='pairs')


        
class ToolOffsetTableModel(QAbstractTableModel):
    def __init__(self, data, headers):
        super().__init__()
        self._data=data
        self._headers=headers
    def rowCount(self, parent=QModelIndex()):
        return len(self._data)

    def columnCount(self, parent=QModelIndex()):
        return len(self._headers)

    def data(self, index, role=Qt.DisplayRole):
        if role == Qt.DisplayRole:
            row = index.row()
            col = index.column()
            if 0 <= row < len(self._data) and 0 <= col < len(self._data[row]):
                return self._data[row][col]
        elif role == Qt.TextAlignmentRole:
            return Qt.AlignCenter
        return None

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role == Qt.DisplayRole:
            if orientation == Qt.Horizontal:
                if 0 <= section < len(self._headers):
                    return self._headers[section]
            else:  # 垂直表头，显示行号
                return str(section + 1)
        return None

@dataclass
class DefectData:
    # 保存背钻AOI扫描的每个点数据
    x: float
    y: float
    toolNo: str = ''
    toolDepth: float = 0.0
    drlPosX: str = ''
    drlPosY: str = ''
    specDrlSize: float = 0.0
    specBdSize: float = 0.0
    measDrlSize: float = 0.0
    measBdSize: float = 0.0
    measBias: float = 0.0
    measMinRing: float = 0.0
    measDrlBiasX: float = 0.0
    measDrlBiasY: float = 0.0
    measBdBiasX: float = 0.0
    measBdBiasY: float = 0.0
    measBiasX: float = 0.0
    measBiasY: float = 0.0
    defectType: str = ''

class PlotItemData:
    '''将点对象数组转换为可迭代的 Pyqtgraph 绘图数据'''

    def __init__(self, points, size=5, color='#FFFFFF'):
        self.points = points
        self.size = size
        self.color = color
        self.__index = None

    def __len__(self):
        return len(self.points)

    def __iter__(self):
        return self

    def __getitem__(self, index):
        point = self.points[index]
        return {
            'pos': [point.x, point.y],
            'size': self.size,
            'brush': self.color,
            'data': point
        }

    def __next__(self):
        if self.__index is None:
            self.__index = 0
        if self.__index < len(self.points):
            point = self.points[self.__index]
            self.__index += 1
            if point.defectType in self.colors:
                size=self.defect_size
                color=pg.mkBrush(self.colors[point.defectType])
            elif point.defectType:
                size=self.defect_size
                color=pg.mkBrush(self.colors['Other'])
            else:
                size=self.normal_size
                color=pg.mkBrush(self.colors['Normal'])
            return {
                'pos': [point.x, point.y],
                'size': size,
                'brush': color,
                'data': point
            }
        else:
            self.__index = None
            raise StopIteration
        
def parsePos(s, leadingZero=True, length=3)->float:
    '''
    将文本坐标值转换为浮点数
    leadingZero: 是否为前导零格式，为False时表示为后导零格式（省略前导零）
    length: 前导零格式时表示整数的位数，后导零格式时表示小数的位数
    '''
    if type(s) is str:
        s = s.strip()
        if '.' in s:
            return float(s)
    elif type(s) in [float, int]:
        return float(s)
    else:
        raise ValueError('Invalid data type!')

    sign = 1
    if s[0:1] == "-":
        sign = -1
        s = s[1:]
    if leadingZero:
        # 前补零时 length 表示整数位数
        if len(s) < length:
            integer = s.ljust(length, '0')
            decimal = '0'
        else:
            integer = s[:length]
            decimal = s[length:]
    else:
        # 后补零时 length 表示小数位数
        if len(s) < length:
            integer = '0'
            decimal = s.rjust(length, '0')
        else:
            integer = s[:-length]
            decimal = s[-length:]
    return sign * float('{}.{}'.format(integer, decimal))


if __name__ == '__main__':
    app = QApplication([])
    win = PlotWindow()
    win.show()
    app.exec()

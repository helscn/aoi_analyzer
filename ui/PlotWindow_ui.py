# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'PlotWindow.ui'
##
## Created by: Qt User Interface Compiler version 6.5.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame,
    QGridLayout, QGroupBox, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QSizePolicy,
    QSpacerItem, QStatusBar, QTableView, QToolBar,
    QVBoxLayout, QWidget)

from pyqtgraph import PlotWidget
import resource_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1154, 765)
        icon = QIcon()
        icon.addFile(u":/scatter.png", QSize(), QIcon.Normal, QIcon.Off)
        MainWindow.setWindowIcon(icon)
        self.actionOpen = QAction(MainWindow)
        self.actionOpen.setObjectName(u"actionOpen")
        self.actionOpen.setMenuRole(QAction.NoRole)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_5 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.groupBox_2 = QGroupBox(self.centralwidget)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.verticalLayout_2 = QVBoxLayout(self.groupBox_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.label_6 = QLabel(self.groupBox_2)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_6, 0, 2, 1, 1)

        self.label_5 = QLabel(self.groupBox_2)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_5, 2, 0, 1, 1)

        self.label_3 = QLabel(self.groupBox_2)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_3, 0, 0, 1, 1)

        self.statOffsetX = QLineEdit(self.groupBox_2)
        self.statOffsetX.setObjectName(u"statOffsetX")
        self.statOffsetX.setMinimumSize(QSize(75, 0))
        self.statOffsetX.setMaximumSize(QSize(70, 16777215))
        self.statOffsetX.setAlignment(Qt.AlignCenter)
        self.statOffsetX.setReadOnly(True)

        self.gridLayout.addWidget(self.statOffsetX, 1, 1, 1, 1)

        self.statScaleX = QLineEdit(self.groupBox_2)
        self.statScaleX.setObjectName(u"statScaleX")
        self.statScaleX.setMinimumSize(QSize(75, 0))
        self.statScaleX.setMaximumSize(QSize(70, 16777215))
        self.statScaleX.setAlignment(Qt.AlignCenter)
        self.statScaleX.setReadOnly(True)

        self.gridLayout.addWidget(self.statScaleX, 2, 1, 1, 1)

        self.label_4 = QLabel(self.groupBox_2)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_4, 1, 0, 1, 1)

        self.label_8 = QLabel(self.groupBox_2)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_8, 2, 2, 1, 1)

        self.label_7 = QLabel(self.groupBox_2)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setAlignment(Qt.AlignCenter)

        self.gridLayout.addWidget(self.label_7, 1, 2, 1, 1)

        self.statDrlOffset = QLineEdit(self.groupBox_2)
        self.statDrlOffset.setObjectName(u"statDrlOffset")
        self.statDrlOffset.setMinimumSize(QSize(75, 0))
        self.statDrlOffset.setMaximumSize(QSize(70, 16777215))
        self.statDrlOffset.setAlignment(Qt.AlignCenter)
        self.statDrlOffset.setReadOnly(True)

        self.gridLayout.addWidget(self.statDrlOffset, 0, 1, 1, 1)

        self.statBdOffset = QLineEdit(self.groupBox_2)
        self.statBdOffset.setObjectName(u"statBdOffset")
        self.statBdOffset.setMinimumSize(QSize(75, 0))
        self.statBdOffset.setMaximumSize(QSize(70, 16777215))
        self.statBdOffset.setAlignment(Qt.AlignCenter)
        self.statBdOffset.setReadOnly(True)

        self.gridLayout.addWidget(self.statBdOffset, 0, 3, 1, 1)

        self.statOffsetY = QLineEdit(self.groupBox_2)
        self.statOffsetY.setObjectName(u"statOffsetY")
        self.statOffsetY.setMinimumSize(QSize(75, 0))
        self.statOffsetY.setMaximumSize(QSize(70, 16777215))
        self.statOffsetY.setAlignment(Qt.AlignCenter)
        self.statOffsetY.setReadOnly(True)

        self.gridLayout.addWidget(self.statOffsetY, 1, 3, 1, 1)

        self.statScaleY = QLineEdit(self.groupBox_2)
        self.statScaleY.setObjectName(u"statScaleY")
        self.statScaleY.setMinimumSize(QSize(75, 0))
        self.statScaleY.setMaximumSize(QSize(70, 16777215))
        self.statScaleY.setAlignment(Qt.AlignCenter)
        self.statScaleY.setReadOnly(True)

        self.gridLayout.addWidget(self.statScaleY, 2, 3, 1, 1)


        self.verticalLayout_2.addLayout(self.gridLayout)


        self.verticalLayout_3.addWidget(self.groupBox_2)

        self.line_3 = QFrame(self.centralwidget)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setFrameShape(QFrame.HLine)
        self.line_3.setFrameShadow(QFrame.Sunken)

        self.verticalLayout_3.addWidget(self.line_3)

        self.groupBox_3 = QGroupBox(self.centralwidget)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.horizontalLayout = QHBoxLayout(self.groupBox_3)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, -1, 0, -1)
        self.toolOffsetView = QTableView(self.groupBox_3)
        self.toolOffsetView.setObjectName(u"toolOffsetView")
        self.toolOffsetView.setMinimumSize(QSize(0, 200))

        self.horizontalLayout.addWidget(self.toolOffsetView)

        self.verticalSpacer = QSpacerItem(5, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)

        self.horizontalLayout.addItem(self.verticalSpacer)

        self.horizontalLayout.setStretch(0, 1)

        self.verticalLayout_3.addWidget(self.groupBox_3)

        self.line_4 = QFrame(self.centralwidget)
        self.line_4.setObjectName(u"line_4")
        self.line_4.setFrameShape(QFrame.HLine)
        self.line_4.setFrameShadow(QFrame.Sunken)

        self.verticalLayout_3.addWidget(self.line_4)

        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.verticalLayout = QVBoxLayout(self.groupBox)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.gridLayout_3 = QGridLayout()
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.label_44 = QLabel(self.groupBox)
        self.label_44.setObjectName(u"label_44")
        self.label_44.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_44, 5, 2, 1, 1)

        self.label_33 = QLabel(self.groupBox)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_33, 5, 0, 1, 1)

        self.drlPosX = QLineEdit(self.groupBox)
        self.drlPosX.setObjectName(u"drlPosX")
        self.drlPosX.setMinimumSize(QSize(75, 0))
        self.drlPosX.setAlignment(Qt.AlignCenter)
        self.drlPosX.setReadOnly(True)

        self.gridLayout_3.addWidget(self.drlPosX, 1, 1, 1, 1)

        self.measBias = QLineEdit(self.groupBox)
        self.measBias.setObjectName(u"measBias")
        self.measBias.setMinimumSize(QSize(75, 0))
        self.measBias.setAlignment(Qt.AlignCenter)
        self.measBias.setReadOnly(True)

        self.gridLayout_3.addWidget(self.measBias, 4, 1, 1, 1)

        self.drlPosY = QLineEdit(self.groupBox)
        self.drlPosY.setObjectName(u"drlPosY")
        self.drlPosY.setMinimumSize(QSize(75, 0))
        self.drlPosY.setAlignment(Qt.AlignCenter)
        self.drlPosY.setReadOnly(True)

        self.gridLayout_3.addWidget(self.drlPosY, 1, 3, 1, 1)

        self.label_9 = QLabel(self.groupBox)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_9, 7, 0, 1, 1)

        self.measBdBiasY = QLineEdit(self.groupBox)
        self.measBdBiasY.setObjectName(u"measBdBiasY")
        self.measBdBiasY.setMinimumSize(QSize(75, 0))
        self.measBdBiasY.setAlignment(Qt.AlignCenter)
        self.measBdBiasY.setReadOnly(True)

        self.gridLayout_3.addWidget(self.measBdBiasY, 6, 3, 1, 1)

        self.label_39 = QLabel(self.groupBox)
        self.label_39.setObjectName(u"label_39")
        self.label_39.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_39, 6, 0, 1, 1)

        self.label_35 = QLabel(self.groupBox)
        self.label_35.setObjectName(u"label_35")
        self.label_35.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_35, 2, 0, 1, 1)

        self.label_34 = QLabel(self.groupBox)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_34, 1, 0, 1, 1)

        self.toolNo = QLineEdit(self.groupBox)
        self.toolNo.setObjectName(u"toolNo")
        self.toolNo.setMinimumSize(QSize(75, 0))
        self.toolNo.setAlignment(Qt.AlignCenter)
        self.toolNo.setReadOnly(True)

        self.gridLayout_3.addWidget(self.toolNo, 0, 1, 1, 1)

        self.specDrlSize = QLineEdit(self.groupBox)
        self.specDrlSize.setObjectName(u"specDrlSize")
        self.specDrlSize.setMinimumSize(QSize(75, 0))
        self.specDrlSize.setAlignment(Qt.AlignCenter)
        self.specDrlSize.setReadOnly(True)

        self.gridLayout_3.addWidget(self.specDrlSize, 2, 1, 1, 1)

        self.specBdSize = QLineEdit(self.groupBox)
        self.specBdSize.setObjectName(u"specBdSize")
        self.specBdSize.setMinimumSize(QSize(75, 0))
        self.specBdSize.setAlignment(Qt.AlignCenter)
        self.specBdSize.setReadOnly(True)

        self.gridLayout_3.addWidget(self.specBdSize, 2, 3, 1, 1)

        self.measDrlBiasX = QLineEdit(self.groupBox)
        self.measDrlBiasX.setObjectName(u"measDrlBiasX")
        self.measDrlBiasX.setMinimumSize(QSize(75, 0))
        self.measDrlBiasX.setAlignment(Qt.AlignCenter)
        self.measDrlBiasX.setReadOnly(True)

        self.gridLayout_3.addWidget(self.measDrlBiasX, 5, 1, 1, 1)

        self.label_38 = QLabel(self.groupBox)
        self.label_38.setObjectName(u"label_38")
        self.label_38.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_38, 0, 0, 1, 1)

        self.measBdDrlBiasX = QLineEdit(self.groupBox)
        self.measBdDrlBiasX.setObjectName(u"measBdDrlBiasX")
        self.measBdDrlBiasX.setMinimumSize(QSize(75, 0))
        self.measBdDrlBiasX.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.measBdDrlBiasX, 7, 1, 1, 1)

        self.measDrlBiasY = QLineEdit(self.groupBox)
        self.measDrlBiasY.setObjectName(u"measDrlBiasY")
        self.measDrlBiasY.setMinimumSize(QSize(75, 0))
        self.measDrlBiasY.setAlignment(Qt.AlignCenter)
        self.measDrlBiasY.setReadOnly(True)

        self.gridLayout_3.addWidget(self.measDrlBiasY, 5, 3, 1, 1)

        self.label_36 = QLabel(self.groupBox)
        self.label_36.setObjectName(u"label_36")
        self.label_36.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_36, 1, 2, 1, 1)

        self.label_37 = QLabel(self.groupBox)
        self.label_37.setObjectName(u"label_37")
        self.label_37.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_37, 0, 2, 1, 1)

        self.label_43 = QLabel(self.groupBox)
        self.label_43.setObjectName(u"label_43")
        self.label_43.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_43, 4, 2, 1, 1)

        self.label_40 = QLabel(self.groupBox)
        self.label_40.setObjectName(u"label_40")
        self.label_40.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_40, 8, 0, 1, 1)

        self.toolDepth = QLineEdit(self.groupBox)
        self.toolDepth.setObjectName(u"toolDepth")
        self.toolDepth.setMinimumSize(QSize(75, 0))
        self.toolDepth.setAlignment(Qt.AlignCenter)
        self.toolDepth.setReadOnly(True)

        self.gridLayout_3.addWidget(self.toolDepth, 0, 3, 1, 1)

        self.measDrlSize = QLineEdit(self.groupBox)
        self.measDrlSize.setObjectName(u"measDrlSize")
        self.measDrlSize.setMinimumSize(QSize(75, 0))
        self.measDrlSize.setAlignment(Qt.AlignCenter)
        self.measDrlSize.setReadOnly(True)

        self.gridLayout_3.addWidget(self.measDrlSize, 3, 1, 1, 1)

        self.label_42 = QLabel(self.groupBox)
        self.label_42.setObjectName(u"label_42")
        self.label_42.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_42, 3, 2, 1, 1)

        self.defectType = QLineEdit(self.groupBox)
        self.defectType.setObjectName(u"defectType")
        self.defectType.setMinimumSize(QSize(75, 0))
        self.defectType.setAlignment(Qt.AlignCenter)
        self.defectType.setReadOnly(True)

        self.gridLayout_3.addWidget(self.defectType, 8, 1, 1, 1)

        self.label_45 = QLabel(self.groupBox)
        self.label_45.setObjectName(u"label_45")
        self.label_45.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_45, 6, 2, 1, 1)

        self.measMinRing = QLineEdit(self.groupBox)
        self.measMinRing.setObjectName(u"measMinRing")
        self.measMinRing.setMinimumSize(QSize(75, 0))
        self.measMinRing.setAlignment(Qt.AlignCenter)
        self.measMinRing.setReadOnly(True)

        self.gridLayout_3.addWidget(self.measMinRing, 4, 3, 1, 1)

        self.label_31 = QLabel(self.groupBox)
        self.label_31.setObjectName(u"label_31")
        self.label_31.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_31, 4, 0, 1, 1)

        self.label_10 = QLabel(self.groupBox)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_10, 7, 2, 1, 1)

        self.measBdDrlBiasY = QLineEdit(self.groupBox)
        self.measBdDrlBiasY.setObjectName(u"measBdDrlBiasY")
        self.measBdDrlBiasY.setMinimumSize(QSize(75, 0))
        self.measBdDrlBiasY.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.measBdDrlBiasY, 7, 3, 1, 1)

        self.measBdBiasX = QLineEdit(self.groupBox)
        self.measBdBiasX.setObjectName(u"measBdBiasX")
        self.measBdBiasX.setMinimumSize(QSize(75, 0))
        self.measBdBiasX.setAlignment(Qt.AlignCenter)
        self.measBdBiasX.setReadOnly(True)

        self.gridLayout_3.addWidget(self.measBdBiasX, 6, 1, 1, 1)

        self.label_41 = QLabel(self.groupBox)
        self.label_41.setObjectName(u"label_41")
        self.label_41.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_41, 2, 2, 1, 1)

        self.measBdSize = QLineEdit(self.groupBox)
        self.measBdSize.setObjectName(u"measBdSize")
        self.measBdSize.setMinimumSize(QSize(75, 0))
        self.measBdSize.setAlignment(Qt.AlignCenter)
        self.measBdSize.setReadOnly(True)

        self.gridLayout_3.addWidget(self.measBdSize, 3, 3, 1, 1)

        self.label_32 = QLabel(self.groupBox)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_32, 3, 0, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout_3)


        self.verticalLayout_3.addWidget(self.groupBox)


        self.horizontalLayout_2.addLayout(self.verticalLayout_3)

        self.line = QFrame(self.centralwidget)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.VLine)
        self.line.setFrameShadow(QFrame.Sunken)

        self.horizontalLayout_2.addWidget(self.line)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"font: 700 10pt \"Microsoft YaHei UI\";")

        self.horizontalLayout_3.addWidget(self.label_2)

        self.defectHoleOffset = QCheckBox(self.centralwidget)
        self.defectHoleOffset.setObjectName(u"defectHoleOffset")
        self.defectHoleOffset.setMaximumSize(QSize(16777215, 28))
        self.defectHoleOffset.setChecked(True)

        self.horizontalLayout_3.addWidget(self.defectHoleOffset)

        self.defectLackDrl = QCheckBox(self.centralwidget)
        self.defectLackDrl.setObjectName(u"defectLackDrl")
        self.defectLackDrl.setMaximumSize(QSize(16777215, 28))
        self.defectLackDrl.setChecked(True)

        self.horizontalLayout_3.addWidget(self.defectLackDrl)

        self.defectLackBd = QCheckBox(self.centralwidget)
        self.defectLackBd.setObjectName(u"defectLackBd")
        self.defectLackBd.setMaximumSize(QSize(16777215, 28))
        self.defectLackBd.setChecked(True)

        self.horizontalLayout_3.addWidget(self.defectLackBd)

        self.defectDrlSize = QCheckBox(self.centralwidget)
        self.defectDrlSize.setObjectName(u"defectDrlSize")
        self.defectDrlSize.setChecked(True)

        self.horizontalLayout_3.addWidget(self.defectDrlSize)

        self.defectBdSize = QCheckBox(self.centralwidget)
        self.defectBdSize.setObjectName(u"defectBdSize")
        self.defectBdSize.setChecked(True)

        self.horizontalLayout_3.addWidget(self.defectBdSize)

        self.defectMinRing = QCheckBox(self.centralwidget)
        self.defectMinRing.setObjectName(u"defectMinRing")
        self.defectMinRing.setChecked(True)

        self.horizontalLayout_3.addWidget(self.defectMinRing)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Expanding, QSizePolicy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer)

        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"font: 700 10pt \"Microsoft YaHei UI\";")

        self.horizontalLayout_3.addWidget(self.label)

        self.biasType = QComboBox(self.centralwidget)
        self.biasType.addItem("")
        self.biasType.addItem("")
        self.biasType.addItem("")
        self.biasType.setObjectName(u"biasType")
        self.biasType.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_3.addWidget(self.biasType)


        self.verticalLayout_4.addLayout(self.horizontalLayout_3)

        self.line_2 = QFrame(self.centralwidget)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.HLine)
        self.line_2.setFrameShadow(QFrame.Sunken)

        self.verticalLayout_4.addWidget(self.line_2)

        self.plot = PlotWidget(self.centralwidget)
        self.plot.setObjectName(u"plot")

        self.verticalLayout_4.addWidget(self.plot)

        self.verticalLayout_4.setStretch(2, 1)

        self.horizontalLayout_2.addLayout(self.verticalLayout_4)

        self.horizontalLayout_2.setStretch(0, 1)
        self.horizontalLayout_2.setStretch(2, 5)

        self.verticalLayout_5.addLayout(self.horizontalLayout_2)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.toolBar = QToolBar(MainWindow)
        self.toolBar.setObjectName(u"toolBar")
        self.toolBar.setMovable(False)
        MainWindow.addToolBar(Qt.TopToolBarArea, self.toolBar)

        self.toolBar.addAction(self.actionOpen)

        self.retranslateUi(MainWindow)

        self.biasType.setCurrentIndex(2)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionOpen.setText(QCoreApplication.translate("MainWindow", u"\u6253\u5f00", None))
#if QT_CONFIG(tooltip)
        self.actionOpen.setToolTip(QCoreApplication.translate("MainWindow", u"\u8bfb\u53d6\u626b\u63cf\u6570\u636e\u5e76\u8fdb\u884c\u5206\u6790", None))
#endif // QT_CONFIG(tooltip)
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"\u80cc\u94bb\u6574\u4f53\u504f\u5b54\u5206\u6790", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"\u80cc\u94bb\u504f\u5b54", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"X\u6da8\u7f29\u504f\u79fb", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"\u94bb\u5b54\u504f\u5b54", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"X\u6574\u4f53\u504f\u79fb", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Y\u6da8\u7f29\u504f\u79fb", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Y\u6574\u4f53\u504f\u79fb", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"\u80cc\u94bb\u5200\u504f\u5b54\u5206\u6790", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"\u5f53\u524d\u9009\u5b9a\u5b54\u4fe1\u606f", None))
        self.label_44.setText(QCoreApplication.translate("MainWindow", u"\u901a\u5b54Y\u504f\u5dee", None))
        self.label_33.setText(QCoreApplication.translate("MainWindow", u"\u901a\u5b54X\u504f\u5dee", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"\u76f8\u5bf9X\u504f\u5dee", None))
        self.label_39.setText(QCoreApplication.translate("MainWindow", u"\u80cc\u94bbX\u504f\u5dee", None))
        self.label_35.setText(QCoreApplication.translate("MainWindow", u"\u8bbe\u8ba1\u901a\u5b54\u76f4\u5f84", None))
        self.label_34.setText(QCoreApplication.translate("MainWindow", u"\u94bb\u5e26X\u5750\u6807", None))
        self.label_38.setText(QCoreApplication.translate("MainWindow", u"\u5200\u53f7", None))
        self.label_36.setText(QCoreApplication.translate("MainWindow", u"\u94bb\u5e26Y\u5750\u6807", None))
        self.label_37.setText(QCoreApplication.translate("MainWindow", u"\u94bb\u6df1", None))
        self.label_43.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5c0f\u5b54\u73af", None))
        self.label_40.setText(QCoreApplication.translate("MainWindow", u"\u7f3a\u9677\u7c7b\u578b", None))
        self.label_42.setText(QCoreApplication.translate("MainWindow", u"\u91cf\u6d4b\u80cc\u94bb\u76f4\u5f84", None))
        self.label_45.setText(QCoreApplication.translate("MainWindow", u"\u80cc\u94bbY\u504f\u5dee", None))
        self.label_31.setText(QCoreApplication.translate("MainWindow", u"\u504f\u5fc3\u503c", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"\u76f8\u5bf9Y\u504f\u5dee", None))
        self.label_41.setText(QCoreApplication.translate("MainWindow", u"\u8bbe\u8ba1\u80cc\u94bb\u76f4\u5f84", None))
        self.label_32.setText(QCoreApplication.translate("MainWindow", u"\u91cf\u6d4b\u901a\u5b54\u76f4\u5f84", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"\u7f3a\u9677\u663e\u793a\uff1a", None))
        self.defectHoleOffset.setText(QCoreApplication.translate("MainWindow", u"\u504f\u5fc3", None))
        self.defectLackDrl.setText(QCoreApplication.translate("MainWindow", u"\u6f0f\u901a\u5b54", None))
        self.defectLackBd.setText(QCoreApplication.translate("MainWindow", u"\u6f0f\u80cc\u94bb", None))
        self.defectDrlSize.setText(QCoreApplication.translate("MainWindow", u"\u901a\u5b54\u5b54\u5f84\u8d85\u5dee", None))
        self.defectBdSize.setText(QCoreApplication.translate("MainWindow", u"\u80cc\u94bb\u5b54\u5f84\u8d85\u5dee", None))
        self.defectMinRing.setText(QCoreApplication.translate("MainWindow", u"\u6700\u5c0f\u5b54\u73af", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u504f\u5dee\u7ebf\u8ba1\u7b97\uff1a", None))
        self.biasType.setItemText(0, QCoreApplication.translate("MainWindow", u"\u901a\u5b54\u504f\u5dee", None))
        self.biasType.setItemText(1, QCoreApplication.translate("MainWindow", u"\u80cc\u94bb\u504f\u5dee", None))
        self.biasType.setItemText(2, QCoreApplication.translate("MainWindow", u"\u80cc\u94bb-\u901a\u5b54\u504f\u5dee", None))

        self.toolBar.setWindowTitle(QCoreApplication.translate("MainWindow", u"toolBar", None))
    # retranslateUi


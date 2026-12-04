# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'appSettingsiJmgMd.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame,
    QGroupBox, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QMainWindow, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QSpinBox, QStackedWidget,
    QTreeView, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(815, 508)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_23 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.label.setFont(font)

        self.verticalLayout_23.addWidget(self.label)

        self.label_19 = QLabel(self.centralwidget)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setAlignment(Qt.AlignmentFlag.AlignJustify|Qt.AlignmentFlag.AlignVCenter)
        self.label_19.setWordWrap(True)

        self.verticalLayout_23.addWidget(self.label_19)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.verticalLayout_22 = QVBoxLayout()
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.perfSettings = QPushButton(self.centralwidget)
        self.perfSettings.setObjectName(u"perfSettings")
        self.perfSettings.setMinimumSize(QSize(160, 40))
        self.perfSettings.setStyleSheet(u"text-align: left; \n"
"background-color: transparent; \n"
"border-radius:15px;\n"
"padding-left: 6px")
        self.perfSettings.setIconSize(QSize(30, 30))
        self.perfSettings.setCheckable(True)
        self.perfSettings.setChecked(False)
        self.perfSettings.setFlat(False)

        self.verticalLayout_22.addWidget(self.perfSettings)

        self.compressSettings = QPushButton(self.centralwidget)
        self.compressSettings.setObjectName(u"compressSettings")
        self.compressSettings.setMinimumSize(QSize(160, 40))
        self.compressSettings.setStyleSheet(u"text-align: left; \n"
"background-color: transparent; \n"
"border-radius:15px;\n"
"padding-left: 6px")
        self.compressSettings.setIconSize(QSize(20, 20))
        self.compressSettings.setCheckable(True)
        self.compressSettings.setFlat(False)

        self.verticalLayout_22.addWidget(self.compressSettings)

        self.databaseSettings = QPushButton(self.centralwidget)
        self.databaseSettings.setObjectName(u"databaseSettings")
        self.databaseSettings.setMinimumSize(QSize(160, 40))
        self.databaseSettings.setStyleSheet(u"text-align: left; \n"
"background-color: transparent; \n"
"border-radius:15px;\n"
"padding-left: 6px")
        self.databaseSettings.setIconSize(QSize(20, 20))
        self.databaseSettings.setCheckable(True)
        self.databaseSettings.setChecked(False)
        self.databaseSettings.setFlat(False)

        self.verticalLayout_22.addWidget(self.databaseSettings)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_22.addItem(self.verticalSpacer_2)


        self.horizontalLayout_5.addLayout(self.verticalLayout_22)

        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.verticalLayout_15 = QVBoxLayout(self.page)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.scrollArea = QScrollArea(self.page)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 623, 399))
        self.verticalLayout_7 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.groupBox = QGroupBox(self.scrollAreaWidgetContents)
        self.groupBox.setObjectName(u"groupBox")
        self.verticalLayout_4 = QVBoxLayout(self.groupBox)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.label_2.setWordWrap(True)

        self.verticalLayout_4.addWidget(self.label_2)

        self.letAppDecideCore = QCheckBox(self.groupBox)
        self.letAppDecideCore.setObjectName(u"letAppDecideCore")

        self.verticalLayout_4.addWidget(self.letAppDecideCore)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMinimumSize(QSize(150, 0))
        self.label_3.setMaximumSize(QSize(150, 16777215))

        self.verticalLayout_3.addWidget(self.label_3)

        self.label_4 = QLabel(self.groupBox)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMinimumSize(QSize(150, 0))
        self.label_4.setMaximumSize(QSize(150, 16777215))

        self.verticalLayout_3.addWidget(self.label_4)


        self.horizontalLayout_2.addLayout(self.verticalLayout_3)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_5 = QLabel(self.groupBox)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setMinimumSize(QSize(20, 0))
        self.label_5.setMaximumSize(QSize(20, 16777215))
        self.label_5.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_5)

        self.label_6 = QLabel(self.groupBox)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMinimumSize(QSize(20, 0))
        self.label_6.setMaximumSize(QSize(20, 16777215))
        self.label_6.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_6)


        self.horizontalLayout_2.addLayout(self.verticalLayout)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.cpuAvailable = QLineEdit(self.groupBox)
        self.cpuAvailable.setObjectName(u"cpuAvailable")

        self.verticalLayout_2.addWidget(self.cpuAvailable)

        self.userDefiniedCPU = QSpinBox(self.groupBox)
        self.userDefiniedCPU.setObjectName(u"userDefiniedCPU")

        self.verticalLayout_2.addWidget(self.userDefiniedCPU)


        self.horizontalLayout_2.addLayout(self.verticalLayout_2)


        self.verticalLayout_4.addLayout(self.horizontalLayout_2)


        self.verticalLayout_7.addWidget(self.groupBox)

        self.groupBox_2 = QGroupBox(self.scrollAreaWidgetContents)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.verticalLayout_6 = QVBoxLayout(self.groupBox_2)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_7 = QLabel(self.groupBox_2)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.label_7.setWordWrap(True)

        self.verticalLayout_5.addWidget(self.label_7)

        self.autoStart = QCheckBox(self.groupBox_2)
        self.autoStart.setObjectName(u"autoStart")

        self.verticalLayout_5.addWidget(self.autoStart)

        self.runAppOnTray = QCheckBox(self.groupBox_2)
        self.runAppOnTray.setObjectName(u"runAppOnTray")

        self.verticalLayout_5.addWidget(self.runAppOnTray)


        self.verticalLayout_6.addLayout(self.verticalLayout_5)


        self.verticalLayout_7.addWidget(self.groupBox_2)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")

        self.verticalLayout_7.addLayout(self.horizontalLayout_6)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_7.addItem(self.verticalSpacer)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_15.addWidget(self.scrollArea)

        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.verticalLayout_14 = QVBoxLayout(self.page_2)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_2 = QScrollArea(self.page_2)
        self.scrollArea_2.setObjectName(u"scrollArea_2")
        self.scrollArea_2.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 341, 458))
        self.verticalLayout_13 = QVBoxLayout(self.scrollAreaWidgetContents_2)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.groupBox_3 = QGroupBox(self.scrollAreaWidgetContents_2)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.verticalLayout_12 = QVBoxLayout(self.groupBox_3)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.label_8 = QLabel(self.groupBox_3)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.label_8.setWordWrap(True)

        self.verticalLayout_12.addWidget(self.label_8)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.verticalLayout_8 = QVBoxLayout()
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_9 = QLabel(self.groupBox_3)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setMinimumSize(QSize(140, 0))
        self.label_9.setMaximumSize(QSize(140, 16777215))

        self.verticalLayout_8.addWidget(self.label_9)

        self.label_10 = QLabel(self.groupBox_3)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setMinimumSize(QSize(140, 0))
        self.label_10.setMaximumSize(QSize(140, 16777215))

        self.verticalLayout_8.addWidget(self.label_10)

        self.label_11 = QLabel(self.groupBox_3)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setMinimumSize(QSize(140, 0))
        self.label_11.setMaximumSize(QSize(140, 16777215))

        self.verticalLayout_8.addWidget(self.label_11)

        self.label_12 = QLabel(self.groupBox_3)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMinimumSize(QSize(140, 0))
        self.label_12.setMaximumSize(QSize(140, 16777215))

        self.verticalLayout_8.addWidget(self.label_12)


        self.horizontalLayout_3.addLayout(self.verticalLayout_8)

        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.label_13 = QLabel(self.groupBox_3)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setMinimumSize(QSize(20, 20))
        self.label_13.setMaximumSize(QSize(20, 20))
        self.label_13.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_9.addWidget(self.label_13)

        self.label_14 = QLabel(self.groupBox_3)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setMinimumSize(QSize(20, 20))
        self.label_14.setMaximumSize(QSize(20, 20))
        self.label_14.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_9.addWidget(self.label_14)

        self.label_15 = QLabel(self.groupBox_3)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setMinimumSize(QSize(20, 20))
        self.label_15.setMaximumSize(QSize(20, 20))
        self.label_15.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_9.addWidget(self.label_15)

        self.label_16 = QLabel(self.groupBox_3)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setMinimumSize(QSize(20, 20))
        self.label_16.setMaximumSize(QSize(20, 20))
        self.label_16.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_9.addWidget(self.label_16)


        self.horizontalLayout_3.addLayout(self.verticalLayout_9)

        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.megaPixel = QSpinBox(self.groupBox_3)
        self.megaPixel.setObjectName(u"megaPixel")
        self.megaPixel.setMinimum(1)
        self.megaPixel.setMaximum(200)
        self.megaPixel.setValue(12)

        self.verticalLayout_10.addWidget(self.megaPixel)

        self.photoQuality = QSpinBox(self.groupBox_3)
        self.photoQuality.setObjectName(u"photoQuality")
        self.photoQuality.setMinimum(1)
        self.photoQuality.setMaximum(100)
        self.photoQuality.setValue(85)

        self.verticalLayout_10.addWidget(self.photoQuality)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.saveLocation = QLineEdit(self.groupBox_3)
        self.saveLocation.setObjectName(u"saveLocation")

        self.horizontalLayout.addWidget(self.saveLocation)

        self.chooseDir = QPushButton(self.groupBox_3)
        self.chooseDir.setObjectName(u"chooseDir")

        self.horizontalLayout.addWidget(self.chooseDir)


        self.verticalLayout_10.addLayout(self.horizontalLayout)

        self.saveFormat = QComboBox(self.groupBox_3)
        self.saveFormat.addItem("")
        self.saveFormat.addItem("")
        self.saveFormat.addItem("")
        self.saveFormat.addItem("")
        self.saveFormat.addItem("")
        self.saveFormat.addItem("")
        self.saveFormat.addItem("")
        self.saveFormat.addItem("")
        self.saveFormat.addItem("")
        self.saveFormat.addItem("")
        self.saveFormat.setObjectName(u"saveFormat")

        self.verticalLayout_10.addWidget(self.saveFormat)


        self.horizontalLayout_3.addLayout(self.verticalLayout_10)


        self.verticalLayout_12.addLayout(self.horizontalLayout_3)


        self.verticalLayout_13.addWidget(self.groupBox_3)

        self.groupBox_4 = QGroupBox(self.scrollAreaWidgetContents_2)
        self.groupBox_4.setObjectName(u"groupBox_4")
        self.verticalLayout_11 = QVBoxLayout(self.groupBox_4)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.resamplingAlgorithm = QComboBox(self.groupBox_4)
        self.resamplingAlgorithm.addItem("")
        self.resamplingAlgorithm.addItem("")
        self.resamplingAlgorithm.addItem("")
        self.resamplingAlgorithm.addItem("")
        self.resamplingAlgorithm.addItem("")
        self.resamplingAlgorithm.addItem("")
        self.resamplingAlgorithm.addItem("")
        self.resamplingAlgorithm.addItem("")
        self.resamplingAlgorithm.setObjectName(u"resamplingAlgorithm")

        self.verticalLayout_11.addWidget(self.resamplingAlgorithm)

        self.resamplingDesc = QLabel(self.groupBox_4)
        self.resamplingDesc.setObjectName(u"resamplingDesc")
        self.resamplingDesc.setAlignment(Qt.AlignmentFlag.AlignJustify|Qt.AlignmentFlag.AlignTop)
        self.resamplingDesc.setWordWrap(True)

        self.verticalLayout_11.addWidget(self.resamplingDesc)


        self.verticalLayout_13.addWidget(self.groupBox_4)

        self.deleteOriginalFile = QCheckBox(self.scrollAreaWidgetContents_2)
        self.deleteOriginalFile.setObjectName(u"deleteOriginalFile")

        self.verticalLayout_13.addWidget(self.deleteOriginalFile)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.recommendedSettings = QPushButton(self.scrollAreaWidgetContents_2)
        self.recommendedSettings.setObjectName(u"recommendedSettings")

        self.horizontalLayout_4.addWidget(self.recommendedSettings)

        self.openSamplePhoto = QPushButton(self.scrollAreaWidgetContents_2)
        self.openSamplePhoto.setObjectName(u"openSamplePhoto")

        self.horizontalLayout_4.addWidget(self.openSamplePhoto)


        self.verticalLayout_13.addLayout(self.horizontalLayout_4)

        self.scrollArea_2.setWidget(self.scrollAreaWidgetContents_2)

        self.verticalLayout_14.addWidget(self.scrollArea_2)

        self.stackedWidget.addWidget(self.page_2)
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.verticalLayout_21 = QVBoxLayout(self.page_3)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.scrollArea_3 = QScrollArea(self.page_3)
        self.scrollArea_3.setObjectName(u"scrollArea_3")
        self.scrollArea_3.setWidgetResizable(True)
        self.scrollAreaWidgetContents_3 = QWidget()
        self.scrollAreaWidgetContents_3.setObjectName(u"scrollAreaWidgetContents_3")
        self.scrollAreaWidgetContents_3.setGeometry(QRect(0, 0, 288, 608))
        self.verticalLayout_20 = QVBoxLayout(self.scrollAreaWidgetContents_3)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.groupBox_5 = QGroupBox(self.scrollAreaWidgetContents_3)
        self.groupBox_5.setObjectName(u"groupBox_5")
        self.verticalLayout_16 = QVBoxLayout(self.groupBox_5)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.label_17 = QLabel(self.groupBox_5)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setAlignment(Qt.AlignmentFlag.AlignJustify|Qt.AlignmentFlag.AlignVCenter)
        self.label_17.setWordWrap(True)

        self.verticalLayout_16.addWidget(self.label_17)

        self.dbOption = QComboBox(self.groupBox_5)
        self.dbOption.addItem("")
        self.dbOption.addItem("")
        self.dbOption.setObjectName(u"dbOption")

        self.verticalLayout_16.addWidget(self.dbOption)


        self.verticalLayout_20.addWidget(self.groupBox_5)

        self.groupBox_7 = QGroupBox(self.scrollAreaWidgetContents_3)
        self.groupBox_7.setObjectName(u"groupBox_7")
        self.verticalLayout_19 = QVBoxLayout(self.groupBox_7)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.verticalLayout_18 = QVBoxLayout()
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.label_18 = QLabel(self.groupBox_7)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setAlignment(Qt.AlignmentFlag.AlignJustify|Qt.AlignmentFlag.AlignVCenter)
        self.label_18.setWordWrap(True)

        self.verticalLayout_18.addWidget(self.label_18)

        self.dbEncryptStatus = QCheckBox(self.groupBox_7)
        self.dbEncryptStatus.setObjectName(u"dbEncryptStatus")

        self.verticalLayout_18.addWidget(self.dbEncryptStatus)


        self.verticalLayout_19.addLayout(self.verticalLayout_18)


        self.verticalLayout_20.addWidget(self.groupBox_7)

        self.groupBox_6 = QGroupBox(self.scrollAreaWidgetContents_3)
        self.groupBox_6.setObjectName(u"groupBox_6")
        self.verticalLayout_17 = QVBoxLayout(self.groupBox_6)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.folderStruct = QTreeView(self.groupBox_6)
        self.folderStruct.setObjectName(u"folderStruct")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.folderStruct.sizePolicy().hasHeightForWidth())
        self.folderStruct.setSizePolicy(sizePolicy)

        self.verticalLayout_17.addWidget(self.folderStruct)


        self.verticalLayout_20.addWidget(self.groupBox_6)

        self.scrollArea_3.setWidget(self.scrollAreaWidgetContents_3)

        self.verticalLayout_21.addWidget(self.scrollArea_3)

        self.stackedWidget.addWidget(self.page_3)

        self.horizontalLayout_5.addWidget(self.stackedWidget)


        self.verticalLayout_23.addLayout(self.horizontalLayout_5)

        self.line_2 = QFrame(self.centralwidget)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_23.addWidget(self.line_2)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)
        self.resamplingAlgorithm.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Pengaturan Aplikasi", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"justify\">Ubah pengaturan aplikasi agar sesuai dengan preferensi Anda dengan tetap memperhatikan risiko akan pengaturan yang ditetapkan. Perlu diingat bahwa perubahan akan disimpan setelah jendela ini ditutup!</p></body></html>", None))
        self.perfSettings.setText(QCoreApplication.translate("MainWindow", u"Performa dan Sistem", None))
        self.compressSettings.setText(QCoreApplication.translate("MainWindow", u"Pengaturan Kompresi", None))
        self.databaseSettings.setText(QCoreApplication.translate("MainWindow", u"Database dan Keamanan", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"Performa CPU", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"justify\">Lebih banyak core yang digunakan akan mempercepat proses kompresi foto, dan sebaliknya. Secara default, sistem menggunakan core CPU sejumlah (maxCore - 2). <span style=\" font-weight:700;\">Harap ubah pengaturan ini dengan hati-hati.</span></p></body></html>", None))
        self.letAppDecideCore.setText(QCoreApplication.translate("MainWindow", u"Biarkan Aplikasi yang Menentukan (Direkomendasikan)", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"CPU Sistem Tersedia", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"CPU Yang Digunakan", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.userDefiniedCPU.setSuffix(QCoreApplication.translate("MainWindow", u" CPU", None))
        self.userDefiniedCPU.setPrefix("")
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"Siklus Hidup Aplikasi", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"justify\">Atur perilaku siklus hidup aplikasi agar sesuai dengan kemampuan perangkat Anda.</p></body></html>", None))
        self.autoStart.setText(QCoreApplication.translate("MainWindow", u"Menyala Otomatis Saat Perangkat Menyala", None))
        self.runAppOnTray.setText(QCoreApplication.translate("MainWindow", u"Minimkan Aplikasi Ke Baki Sistem (Saat Ditutup)", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"Pengaturan Dasar", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"justify\">Ubah opsi kompresi file foto Anda. Sebagai referensi, Google Foto menetapkan kompresi 12Mp bagi gambar yang Anda unggah untuk menghemat penyimpanan. Anda direkomendasikan untuk memilih pengaturan dengan tingkat Megapiksel <span style=\" font-weight:700;\">12Mp</span> dan kualitas gambar <span style=\" font-weight:700;\">85%</span> agar kualitas gambar yang dikompresi tidak menurun secara drastis.</p></body></html>", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Resolusi (Megapiksel)", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Kualitas Dipertahankan", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Lokasi Simpan", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Format Simpan", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.megaPixel.setSuffix(QCoreApplication.translate("MainWindow", u"Mp", None))
#if QT_CONFIG(tooltip)
        self.photoQuality.setToolTip(QCoreApplication.translate("MainWindow", u"Semakin kecil kualitas, semakin blur gambar yang dihasilkan", None))
#endif // QT_CONFIG(tooltip)
        self.photoQuality.setSuffix(QCoreApplication.translate("MainWindow", u"%", None))
#if QT_CONFIG(tooltip)
        self.saveLocation.setToolTip(QCoreApplication.translate("MainWindow", u"Diset secara default. Ubah dengan menekan \"Pilih Folder\" atau drag-n-drop folder ke line edit.", None))
#endif // QT_CONFIG(tooltip)
        self.saveLocation.setInputMask("")
        self.saveLocation.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Mendukung Drag and Drop", None))
        self.chooseDir.setText(QCoreApplication.translate("MainWindow", u"Pilih Folder", None))
        self.saveFormat.setItemText(0, QCoreApplication.translate("MainWindow", u"JPEG", None))
        self.saveFormat.setItemText(1, QCoreApplication.translate("MainWindow", u"JPEG2000", None))
        self.saveFormat.setItemText(2, QCoreApplication.translate("MainWindow", u"PNG", None))
        self.saveFormat.setItemText(3, QCoreApplication.translate("MainWindow", u"HEIF", None))
        self.saveFormat.setItemText(4, QCoreApplication.translate("MainWindow", u"HEIC", None))
        self.saveFormat.setItemText(5, QCoreApplication.translate("MainWindow", u"WEBP", None))
        self.saveFormat.setItemText(6, QCoreApplication.translate("MainWindow", u"BMP", None))
        self.saveFormat.setItemText(7, QCoreApplication.translate("MainWindow", u"TIFF", None))
        self.saveFormat.setItemText(8, QCoreApplication.translate("MainWindow", u"ICO", None))
        self.saveFormat.setItemText(9, QCoreApplication.translate("MainWindow", u"AVIF", None))

        self.groupBox_4.setTitle(QCoreApplication.translate("MainWindow", u"Algoritma Resampling", None))
        self.resamplingAlgorithm.setItemText(0, QCoreApplication.translate("MainWindow", u"NEAREST", None))
        self.resamplingAlgorithm.setItemText(1, QCoreApplication.translate("MainWindow", u"LANCZOS (Direkomendasikan)", None))
        self.resamplingAlgorithm.setItemText(2, QCoreApplication.translate("MainWindow", u"BILINEAR", None))
        self.resamplingAlgorithm.setItemText(3, QCoreApplication.translate("MainWindow", u"BICUBIC", None))
        self.resamplingAlgorithm.setItemText(4, QCoreApplication.translate("MainWindow", u"BOX", None))
        self.resamplingAlgorithm.setItemText(5, QCoreApplication.translate("MainWindow", u"HAMMING", None))
        self.resamplingAlgorithm.setItemText(6, QCoreApplication.translate("MainWindow", u"MKS2013 (Rekomendasi Kedua)", None))
        self.resamplingAlgorithm.setItemText(7, QCoreApplication.translate("MainWindow", u"MKS2021", None))

        self.resamplingDesc.setText(QCoreApplication.translate("MainWindow", u"Pilih algoritma resampling Anda untuk melihat deskripsi.", None))
        self.deleteOriginalFile.setText(QCoreApplication.translate("MainWindow", u"Hapus File Asli (Tidak Direkomendasikan)", None))
#if QT_CONFIG(tooltip)
        self.recommendedSettings.setToolTip(QCoreApplication.translate("MainWindow", u"Gunakan pengaturan yang kami rekomendasikan", None))
#endif // QT_CONFIG(tooltip)
        self.recommendedSettings.setText(QCoreApplication.translate("MainWindow", u"Pengaturan Rekomendasi", None))
#if QT_CONFIG(tooltip)
        self.openSamplePhoto.setToolTip(QCoreApplication.translate("MainWindow", u"Buka jendela untuk melihat perbedaan setiap pengaturan terhadap foto (menggunakan ikon aplikasi)", None))
#endif // QT_CONFIG(tooltip)
        self.openSamplePhoto.setText(QCoreApplication.translate("MainWindow", u"Buka Sampel Foto", None))
        self.groupBox_5.setTitle(QCoreApplication.translate("MainWindow", u"Lokasi Penyimpanan Database", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"justify\">Ubah pengaturan pada database aplikasi agar sesuai dengan preferensi Anda. Pastikan Anda memahami apa yang sedang Anda atur sendiri untuk mencegah pengaturan tidak disengaja.</p></body></html>", None))
        self.dbOption.setItemText(0, QCoreApplication.translate("MainWindow", u"Gunakan Database Temporer", None))
        self.dbOption.setItemText(1, QCoreApplication.translate("MainWindow", u"Simpan Database pada Folder Aplikasi", None))

        self.groupBox_7.setTitle(QCoreApplication.translate("MainWindow", u"Keamanan Database", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"justify\">Fitur Enkripsi berguna untuk mengamankan privasi data penggunaan Anda (database aplikasi) dengan mengubahnya menjadi tulisan komputer (cipher text) melalui algoritma matematika. Enkripsi, meskipun pada satu sisi dapat memperkuat privasi data Anda, dalam beberapa kasus dapat memperlambat aplikasi dalam memuat akibat proses dekripsi yang berat.</p></body></html>", None))
        self.dbEncryptStatus.setText(QCoreApplication.translate("MainWindow", u"Nyalakan Enkripsi", None))
        self.groupBox_6.setTitle(QCoreApplication.translate("MainWindow", u"Skema Database", None))
    # retranslateUi


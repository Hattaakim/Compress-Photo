# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'aboutAppWnOaUY.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QMainWindow, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(314, 392)
        MainWindow.setMaximumSize(QSize(320, 400))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_3 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.appIcon = QLabel(self.centralwidget)
        self.appIcon.setObjectName(u"appIcon")
        self.appIcon.setMinimumSize(QSize(50, 50))
        self.appIcon.setMaximumSize(QSize(50, 50))

        self.horizontalLayout_2.addWidget(self.appIcon)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(15)
        font.setBold(True)
        self.label.setFont(font)

        self.verticalLayout_2.addWidget(self.label)

        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        font1 = QFont()
        font1.setFamilies([u"Yu Gothic UI"])
        font1.setPointSize(11)
        font1.setBold(True)
        self.label_2.setFont(font1)

        self.verticalLayout_2.addWidget(self.label_2)


        self.horizontalLayout_2.addLayout(self.verticalLayout_2)


        self.verticalLayout_3.addLayout(self.horizontalLayout_2)

        self.line_4 = QFrame(self.centralwidget)
        self.line_4.setObjectName(u"line_4")
        self.line_4.setFrameShape(QFrame.Shape.HLine)
        self.line_4.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_3.addWidget(self.line_4)

        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignJustify|Qt.AlignmentFlag.AlignTop)
        self.label_3.setWordWrap(True)

        self.verticalLayout_3.addWidget(self.label_3)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.hattaakimGitHubIcon = QPushButton(self.centralwidget)
        self.hattaakimGitHubIcon.setObjectName(u"hattaakimGitHubIcon")
        self.hattaakimGitHubIcon.setMinimumSize(QSize(50, 50))
        self.hattaakimGitHubIcon.setMaximumSize(QSize(50, 50))
        self.hattaakimGitHubIcon.setIconSize(QSize(50, 50))
        self.hattaakimGitHubIcon.setFlat(True)

        self.horizontalLayout.addWidget(self.hattaakimGitHubIcon)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font)

        self.verticalLayout.addWidget(self.label_4)

        self.label_5 = QLabel(self.centralwidget)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setFont(font1)

        self.verticalLayout.addWidget(self.label_5)


        self.horizontalLayout.addLayout(self.verticalLayout)


        self.verticalLayout_3.addLayout(self.horizontalLayout)

        self.line_2 = QFrame(self.centralwidget)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_3.addWidget(self.line_2)

        self.label_6 = QLabel(self.centralwidget)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setAlignment(Qt.AlignmentFlag.AlignJustify|Qt.AlignmentFlag.AlignTop)
        self.label_6.setWordWrap(True)

        self.verticalLayout_3.addWidget(self.label_6)

        self.verticalSpacer = QSpacerItem(20, 23, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.appIcon.setText("")
        self.label.setText(QCoreApplication.translate("MainWindow", u"Compress Photo", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Versi: 2.0 (Major Release)", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"justify\">Selamat datang di era baru <span style=\" font-weight:700;\">Compress Photo Versi 2.0</span>. Pembaruan mayor ini menghadirkan transformasi antarmuka (GUI) yang mengusung estetika modern, optimalisasi fitur cerdas untuk kemudahan navigasi, personalisasi pengalaman pengguna yang lebih mendalam, serta penyempurnaan algoritma kompresi mutakhir\u2014semuanya dirancang untuk memberikan pengalaman terbaik bagi Anda.</p></body></html>", None))
        self.hattaakimGitHubIcon.setText("")
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Kontributor Utama", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Hattaakim (Github)", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p align=\"justify\">Programmer Fullstack untuk bidang Desktop App Development dengan alat perang berupa Qt6, Python, dan library-library pendukung lainnya. Senang bertemu dengan Anda!</p></body></html>", None))
    # retranslateUi


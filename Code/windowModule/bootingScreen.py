# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'bootingScreenVNaYKm.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(820, 485)
        MainWindow.setMinimumSize(QSize(820, 485))
        MainWindow.setMaximumSize(QSize(820, 485))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.PhotoCompressPoster = QLabel(self.centralwidget)
        self.PhotoCompressPoster.setObjectName(u"PhotoCompressPoster")
        self.PhotoCompressPoster.setMinimumSize(QSize(800, 400))
        self.PhotoCompressPoster.setMaximumSize(QSize(800, 400))

        self.verticalLayout.addWidget(self.PhotoCompressPoster)

        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(15)
        font.setBold(True)
        self.label.setFont(font)

        self.verticalLayout.addWidget(self.label)

        self.loadingStatusText = QLabel(self.centralwidget)
        self.loadingStatusText.setObjectName(u"loadingStatusText")
        self.loadingStatusText.setWordWrap(True)

        self.verticalLayout.addWidget(self.loadingStatusText)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.PhotoCompressPoster.setText("")
        self.label.setText(QCoreApplication.translate("MainWindow", u"Compress Photo 2.0", None))
        self.loadingStatusText.setText("")
    # retranslateUi


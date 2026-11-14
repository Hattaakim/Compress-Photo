# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'deleteConfirmationNTEhTd.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(410, 240)
        MainWindow.setMaximumSize(QSize(410, 240))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_4 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setFamilies([u"Segoe UI"])
        font.setPointSize(15)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.verticalLayout_4.addWidget(self.label)

        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignJustify|Qt.AlignmentFlag.AlignTop)
        self.label_2.setWordWrap(True)

        self.verticalLayout_4.addWidget(self.label_2)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMinimumSize(QSize(140, 0))
        self.label_3.setMaximumSize(QSize(140, 16777215))

        self.verticalLayout_3.addWidget(self.label_3)

        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMinimumSize(QSize(140, 0))
        self.label_4.setMaximumSize(QSize(140, 16777215))

        self.verticalLayout_3.addWidget(self.label_4)

        self.label_5 = QLabel(self.centralwidget)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setMinimumSize(QSize(140, 0))
        self.label_5.setMaximumSize(QSize(140, 16777215))

        self.verticalLayout_3.addWidget(self.label_5)


        self.horizontalLayout_4.addLayout(self.verticalLayout_3)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_10 = QLabel(self.centralwidget)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setMinimumSize(QSize(20, 20))
        self.label_10.setMaximumSize(QSize(20, 20))
        self.label_10.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.label_10)

        self.label_11 = QLabel(self.centralwidget)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setMinimumSize(QSize(20, 20))
        self.label_11.setMaximumSize(QSize(20, 20))
        self.label_11.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.label_11)

        self.label_12 = QLabel(self.centralwidget)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMinimumSize(QSize(20, 20))
        self.label_12.setMaximumSize(QSize(20, 20))
        self.label_12.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.label_12)


        self.horizontalLayout_4.addLayout(self.verticalLayout_2)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.fileName = QLineEdit(self.centralwidget)
        self.fileName.setObjectName(u"fileName")

        self.verticalLayout.addWidget(self.fileName)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.filePath0 = QLineEdit(self.centralwidget)
        self.filePath0.setObjectName(u"filePath0")

        self.horizontalLayout.addWidget(self.filePath0)

        self.file0Explorer = QPushButton(self.centralwidget)
        self.file0Explorer.setObjectName(u"file0Explorer")
        self.file0Explorer.setMinimumSize(QSize(30, 30))
        self.file0Explorer.setMaximumSize(QSize(30, 30))

        self.horizontalLayout.addWidget(self.file0Explorer)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.filePath1 = QLineEdit(self.centralwidget)
        self.filePath1.setObjectName(u"filePath1")

        self.horizontalLayout_3.addWidget(self.filePath1)

        self.file1Explorer = QPushButton(self.centralwidget)
        self.file1Explorer.setObjectName(u"file1Explorer")
        self.file1Explorer.setMinimumSize(QSize(30, 30))
        self.file1Explorer.setMaximumSize(QSize(30, 30))

        self.horizontalLayout_3.addWidget(self.file1Explorer)


        self.verticalLayout.addLayout(self.horizontalLayout_3)


        self.horizontalLayout_4.addLayout(self.verticalLayout)


        self.verticalLayout_4.addLayout(self.horizontalLayout_4)

        self.deleteRealFile = QCheckBox(self.centralwidget)
        self.deleteRealFile.setObjectName(u"deleteRealFile")

        self.verticalLayout_4.addWidget(self.deleteRealFile)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.cancel = QPushButton(self.centralwidget)
        self.cancel.setObjectName(u"cancel")

        self.horizontalLayout_2.addWidget(self.cancel)

        self.confirmOk = QPushButton(self.centralwidget)
        self.confirmOk.setObjectName(u"confirmOk")

        self.horizontalLayout_2.addWidget(self.confirmOk)


        self.verticalLayout_4.addLayout(self.horizontalLayout_2)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Konfirmasi Penghapusan", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Berikut ini disajukan data foto pada kolom yang Anda tekan. Mohon perhatikan dengan baik sebelum mengambil aksi.", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Nama File", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Lokasi File Awal", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Lokasi Hasil", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"=", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"=", None))
#if QT_CONFIG(tooltip)
        self.file0Explorer.setToolTip(QCoreApplication.translate("MainWindow", u"Lihat hasil kompresi pada folder", None))
#endif // QT_CONFIG(tooltip)
        self.file0Explorer.setText("")
#if QT_CONFIG(tooltip)
        self.file1Explorer.setToolTip(QCoreApplication.translate("MainWindow", u"Lihat hasil kompresi pada folder", None))
#endif // QT_CONFIG(tooltip)
        self.file1Explorer.setText("")
        self.deleteRealFile.setText(QCoreApplication.translate("MainWindow", u"Hapus juga foto hasil kompresi pada disk!", None))
        self.cancel.setText(QCoreApplication.translate("MainWindow", u"Batal", None))
        self.confirmOk.setText(QCoreApplication.translate("MainWindow", u"Konfirmasi", None))
    # retranslateUi


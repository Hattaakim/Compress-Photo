# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MainWindowGAknUs.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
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
from PySide6.QtWidgets import (QApplication, QFrame, QGroupBox, QHBoxLayout,
    QHeaderView, QLabel, QMainWindow, QMenu,
    QMenuBar, QProgressBar, QSizePolicy, QSpacerItem,
    QTableView, QToolButton, QTreeView, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(910, 781)
        self.cpuThreadAuto = QAction(MainWindow)
        self.cpuThreadAuto.setObjectName(u"cpuThreadAuto")
        self.cpuThreadAuto.setCheckable(True)
        self.cpuThreadUserSet = QAction(MainWindow)
        self.cpuThreadUserSet.setObjectName(u"cpuThreadUserSet")
        self.cpuThreadUserSet.setCheckable(True)
        self.autoStartOn = QAction(MainWindow)
        self.autoStartOn.setObjectName(u"autoStartOn")
        self.autoStartOn.setCheckable(True)
        self.autoStartOff = QAction(MainWindow)
        self.autoStartOff.setObjectName(u"autoStartOff")
        self.autoStartOff.setCheckable(True)
        self.actionTentang_Aplikasi = QAction(MainWindow)
        self.actionTentang_Aplikasi.setObjectName(u"actionTentang_Aplikasi")
        self.actionHalaman_Github = QAction(MainWindow)
        self.actionHalaman_Github.setObjectName(u"actionHalaman_Github")
        self.actionHalaman_Instagram = QAction(MainWindow)
        self.actionHalaman_Instagram.setObjectName(u"actionHalaman_Instagram")
        self.actionHubungi_Developer_Email = QAction(MainWindow)
        self.actionHubungi_Developer_Email.setObjectName(u"actionHubungi_Developer_Email")
        self.actionMinimkan_Aplikasi_ke_Baki = QAction(MainWindow)
        self.actionMinimkan_Aplikasi_ke_Baki.setObjectName(u"actionMinimkan_Aplikasi_ke_Baki")
        self.actionMinimkan_Aplikasi_ke_Baki.setCheckable(True)
        self.actionDatabaseTemporer = QAction(MainWindow)
        self.actionDatabaseTemporer.setObjectName(u"actionDatabaseTemporer")
        self.actionDatabaseTemporer.setCheckable(True)
        self.actionFolder_Aplikasi = QAction(MainWindow)
        self.actionFolder_Aplikasi.setObjectName(u"actionFolder_Aplikasi")
        self.actionFolder_Aplikasi.setCheckable(True)
        self.actionPilih_Folder = QAction(MainWindow)
        self.actionPilih_Folder.setObjectName(u"actionPilih_Folder")
        self.actionPilih_Folder.setCheckable(True)
        self.actionSimpan_Dalam_Folder_Aplikasi = QAction(MainWindow)
        self.actionSimpan_Dalam_Folder_Aplikasi.setObjectName(u"actionSimpan_Dalam_Folder_Aplikasi")
        self.actionSimpan_Di = QAction(MainWindow)
        self.actionSimpan_Di.setObjectName(u"actionSimpan_Di")
        self.actionGunakan_Enkripsi_untuk_Mengamankan_Database = QAction(MainWindow)
        self.actionGunakan_Enkripsi_untuk_Mengamankan_Database.setObjectName(u"actionGunakan_Enkripsi_untuk_Mengamankan_Database")
        self.actionGunakan_Enkripsi_untuk_Mengamankan_Database.setCheckable(True)
        self.actionJangan_Gunakan_Enkripsi = QAction(MainWindow)
        self.actionJangan_Gunakan_Enkripsi.setObjectName(u"actionJangan_Gunakan_Enkripsi")
        self.actionJangan_Gunakan_Enkripsi.setCheckable(True)
        self.bukaPengaturanDb = QAction(MainWindow)
        self.bukaPengaturanDb.setObjectName(u"bukaPengaturanDb")
        self.openDbSettings = QAction(MainWindow)
        self.openDbSettings.setObjectName(u"openDbSettings")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.addJob = QToolButton(self.centralwidget)
        self.addJob.setObjectName(u"addJob")
        self.addJob.setMinimumSize(QSize(70, 80))
        self.addJob.setMaximumSize(QSize(70, 80))
        self.addJob.setStyleSheet(u"background-color:transparent;\n"
"border:0px")
        self.addJob.setIconSize(QSize(40, 40))
        self.addJob.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout.addWidget(self.addJob)

        self.deleteSelected = QToolButton(self.centralwidget)
        self.deleteSelected.setObjectName(u"deleteSelected")
        self.deleteSelected.setMinimumSize(QSize(70, 80))
        self.deleteSelected.setMaximumSize(QSize(70, 80))
        self.deleteSelected.setStyleSheet(u"background-color:transparent;\n"
"border:0px")
        self.deleteSelected.setIconSize(QSize(40, 40))
        self.deleteSelected.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout.addWidget(self.deleteSelected)

        self.cancelDeleteSelected = QToolButton(self.centralwidget)
        self.cancelDeleteSelected.setObjectName(u"cancelDeleteSelected")
        self.cancelDeleteSelected.setMinimumSize(QSize(70, 80))
        self.cancelDeleteSelected.setMaximumSize(QSize(70, 80))
        self.cancelDeleteSelected.setStyleSheet(u"background-color:transparent;\n"
"border:0px")
        self.cancelDeleteSelected.setIconSize(QSize(40, 40))
        self.cancelDeleteSelected.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout.addWidget(self.cancelDeleteSelected)

        self.line = QFrame(self.centralwidget)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.VLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.horizontalLayout.addWidget(self.line)

        self.startVerify = QToolButton(self.centralwidget)
        self.startVerify.setObjectName(u"startVerify")
        self.startVerify.setMinimumSize(QSize(70, 80))
        self.startVerify.setMaximumSize(QSize(70, 80))
        self.startVerify.setStyleSheet(u"background-color:transparent;\n"
"border:0px")
        self.startVerify.setIconSize(QSize(40, 40))
        self.startVerify.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout.addWidget(self.startVerify)

        self.appSettings = QToolButton(self.centralwidget)
        self.appSettings.setObjectName(u"appSettings")
        self.appSettings.setMinimumSize(QSize(70, 80))
        self.appSettings.setMaximumSize(QSize(70, 80))
        self.appSettings.setStyleSheet(u"background-color:transparent;\n"
"border:0px")
        self.appSettings.setIconSize(QSize(40, 40))
        self.appSettings.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout.addWidget(self.appSettings)

        self.startCompress = QToolButton(self.centralwidget)
        self.startCompress.setObjectName(u"startCompress")
        self.startCompress.setMinimumSize(QSize(70, 80))
        self.startCompress.setMaximumSize(QSize(70, 80))
        self.startCompress.setStyleSheet(u"background-color:transparent;\n"
"border:0px")
        self.startCompress.setIconSize(QSize(40, 40))
        self.startCompress.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout.addWidget(self.startCompress)

        self.line_2 = QFrame(self.centralwidget)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.Shape.VLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.horizontalLayout.addWidget(self.line_2)

        self.revealFile = QToolButton(self.centralwidget)
        self.revealFile.setObjectName(u"revealFile")
        self.revealFile.setMinimumSize(QSize(70, 80))
        self.revealFile.setMaximumSize(QSize(70, 80))
        self.revealFile.setStyleSheet(u"background-color:transparent;\n"
"border:0px")
        self.revealFile.setIconSize(QSize(40, 40))
        self.revealFile.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout.addWidget(self.revealFile)

        self.reloadTable = QToolButton(self.centralwidget)
        self.reloadTable.setObjectName(u"reloadTable")
        self.reloadTable.setMinimumSize(QSize(70, 80))
        self.reloadTable.setMaximumSize(QSize(70, 80))
        self.reloadTable.setStyleSheet(u"background-color:transparent;\n"
"border:0px")
        self.reloadTable.setIconSize(QSize(40, 40))
        self.reloadTable.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextUnderIcon)

        self.horizontalLayout.addWidget(self.reloadTable)

        self.line_3 = QFrame(self.centralwidget)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setFrameShape(QFrame.Shape.VLine)
        self.line_3.setFrameShadow(QFrame.Shadow.Sunken)

        self.horizontalLayout.addWidget(self.line_3)

        self.runningProgress = QGroupBox(self.centralwidget)
        self.runningProgress.setObjectName(u"runningProgress")
        font = QFont()
        font.setPointSize(10)
        font.setBold(True)
        self.runningProgress.setFont(font)
        self.verticalLayout_2 = QVBoxLayout(self.runningProgress)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.runningProgressBar = QProgressBar(self.runningProgress)
        self.runningProgressBar.setObjectName(u"runningProgressBar")
        self.runningProgressBar.setStyleSheet(u"QProgressBar{\n"
"	border: 2px solid transparent;\n"
"	background: transparent;\n"
"	text-align: center\n"
"}\n"
"QProgressBar::chunk{\n"
"	background: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 rgba(0, 190, 0, 255), stop:1 rgba(95, 255, 0, 255));\n"
"	border-radius:8px\n"
"}")
        self.runningProgressBar.setValue(24)

        self.verticalLayout_2.addWidget(self.runningProgressBar)

        self.RunningProgressCaption = QLabel(self.runningProgress)
        self.RunningProgressCaption.setObjectName(u"RunningProgressCaption")
        font1 = QFont()
        font1.setPointSize(9)
        font1.setBold(False)
        self.RunningProgressCaption.setFont(font1)
        self.RunningProgressCaption.setAlignment(Qt.AlignmentFlag.AlignJustify|Qt.AlignmentFlag.AlignTop)

        self.verticalLayout_2.addWidget(self.RunningProgressCaption)


        self.horizontalLayout.addWidget(self.runningProgress)

        self.horizontalSpacer = QSpacerItem(261, 77, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.pageNavigator = QTreeView(self.centralwidget)
        self.pageNavigator.setObjectName(u"pageNavigator")
        self.pageNavigator.setMaximumSize(QSize(180, 16777215))

        self.horizontalLayout_2.addWidget(self.pageNavigator)

        self.universalTableView = QTableView(self.centralwidget)
        self.universalTableView.setObjectName(u"universalTableView")

        self.horizontalLayout_2.addWidget(self.universalTableView)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 910, 33))
        self.menuTentang = QMenu(self.menubar)
        self.menuTentang.setObjectName(u"menuTentang")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.menuTentang.menuAction())
        self.menuTentang.addAction(self.actionTentang_Aplikasi)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.cpuThreadAuto.setText(QCoreApplication.translate("MainWindow", u"Ditentukan Otomatis", None))
        self.cpuThreadUserSet.setText(QCoreApplication.translate("MainWindow", u"Ditentukan Pengguna", None))
        self.autoStartOn.setText(QCoreApplication.translate("MainWindow", u"Jalankan Aplikasi Saat Perangkat Dimulai", None))
        self.autoStartOff.setText(QCoreApplication.translate("MainWindow", u"Tidak Ditentukan", None))
        self.actionTentang_Aplikasi.setText(QCoreApplication.translate("MainWindow", u"Tentang Aplikasi", None))
        self.actionHalaman_Github.setText(QCoreApplication.translate("MainWindow", u"Halaman Github", None))
        self.actionHalaman_Instagram.setText(QCoreApplication.translate("MainWindow", u"Halaman Instagram", None))
        self.actionHubungi_Developer_Email.setText(QCoreApplication.translate("MainWindow", u"Hubungi Developer (Email)", None))
        self.actionMinimkan_Aplikasi_ke_Baki.setText(QCoreApplication.translate("MainWindow", u"Minimkan Aplikasi ke Baki", None))
        self.actionDatabaseTemporer.setText(QCoreApplication.translate("MainWindow", u"Gunakan Database Temporer", None))
        self.actionFolder_Aplikasi.setText(QCoreApplication.translate("MainWindow", u"Folder Aplikasi", None))
        self.actionPilih_Folder.setText(QCoreApplication.translate("MainWindow", u"Pilih Folder...", None))
        self.actionSimpan_Dalam_Folder_Aplikasi.setText(QCoreApplication.translate("MainWindow", u"Simpan Dalam Folder Aplikasi", None))
        self.actionSimpan_Di.setText(QCoreApplication.translate("MainWindow", u"Simpan Di...", None))
        self.actionGunakan_Enkripsi_untuk_Mengamankan_Database.setText(QCoreApplication.translate("MainWindow", u"Gunakan Enkripsi untuk Mengamankan Database", None))
        self.actionJangan_Gunakan_Enkripsi.setText(QCoreApplication.translate("MainWindow", u"Jangan Gunakan Enkripsi", None))
        self.bukaPengaturanDb.setText(QCoreApplication.translate("MainWindow", u"Buka Pengaturan Database", None))
        self.openDbSettings.setText(QCoreApplication.translate("MainWindow", u"Pengaturan Database", None))
        self.addJob.setText(QCoreApplication.translate("MainWindow", u"Tambah File\n"
"atau Foto", None))
        self.deleteSelected.setText(QCoreApplication.translate("MainWindow", u"Hapus File\n"
"Terpilih", None))
        self.cancelDeleteSelected.setText(QCoreApplication.translate("MainWindow", u"Batal Hapus\n"
"File Terpilih", None))
        self.startVerify.setText(QCoreApplication.translate("MainWindow", u"Verifikasi\n"
"File", None))
        self.appSettings.setText(QCoreApplication.translate("MainWindow", u"Pengaturan\n"
"Aplikasi", None))
        self.startCompress.setText(QCoreApplication.translate("MainWindow", u"Mulai\n"
"Kompresi", None))
        self.revealFile.setText(QCoreApplication.translate("MainWindow", u"Tunjukkan\n"
"File", None))
        self.reloadTable.setText(QCoreApplication.translate("MainWindow", u"Refresh\n"
"Tabel", None))
        self.runningProgress.setTitle(QCoreApplication.translate("MainWindow", u"Proses Sedang Berjalan", None))
        self.RunningProgressCaption.setText(QCoreApplication.translate("MainWindow", u"A bit caption about the process", None))
        self.menuTentang.setTitle(QCoreApplication.translate("MainWindow", u"Informasi", None))
    # retranslateUi


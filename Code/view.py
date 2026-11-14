from PySide6.QtWidgets import (QAbstractItemView, 
                               QApplication, QFileDialog, 
                               QGraphicsScene, QGraphicsView, 
                               QMainWindow, QMessageBox, 
                               QStyledItemDelegate, QTableView, 
                               QTreeView, QSystemTrayIcon, QMenu)
from PySide6.QtCore import (QCoreApplication, QEvent, QFile, 
                            QIODevice, QModelIndex, 
                            QObject, QSize, QStandardPaths, 
                            QThread, QTimer, Qt, Signal)
from PySide6.QtGui import (QIcon, QImage, QAction,
                           QPainter, QPixmap, QStandardItem, 
                           QStandardItemModel)
from PySide6.QtNetwork import (QLocalServer, QLocalSocket)
from PySide6.QtSql import (QSqlRecord, QSqlTableModel)

import sys, os, math, shiboken6, gc, subprocess, pillow_heif, io, tempfile, webbrowser, pathlib
from datetime import datetime
from dataclasses import dataclass
from typing import Literal, Callable
from multiprocessing import Pool, cpu_count, Queue, Pipe, Process
from PIL import Image
from PIL.ImageQt import ImageQt
from collections import Counter

######### Externally Managed Module #########
from managedModule import backend, compressModule

######### Assets File ############
from assets import resources

######### Window ##########
from windowModule import (MainWindow, selectNewFile, 
                          PerfSettingCPU, CompressSettings, 
                          pictureSample, compressConfirmation, 
                          aboutApp, deleteConfirmation)

######### Global Const #########
APPID = "Compress Foto@hattaakim"
pillow_heif.register_heif_opener()

######### Custom Class For Struct ########
@dataclass
class allTableModelStruct:
    """Struct dictionary untuk merangkap (nama tabel sql, init delegate, whichButtonEnabled, whichButtonDisabled)"""
    name: str
    init_delegate: Callable
    enabledButton: list
    disabledButton: list

@dataclass
class saveFormatDictStruct:
    """Struct dictionary untuk merangkap (index, format di QComboBox, format System)"""
    formatComboBox: str
    formatSystem: str

######### Internal Functions ##########
def makeStandardItem(text, alignment=Qt.AlignmentFlag.AlignCenter):
    item = QStandardItem(text)
    item.setTextAlignment(alignment)
    return item

def chooseFiles(parent, judul:str):
    """Buat memunculkan dialog file choose besar, khusus extension gambar"""
    downloadsPath = QStandardPaths.writableLocation(
        QStandardPaths.DownloadLocation
    )
    validExt = ['.jpg', '.jpeg', '.png', '.webp', 'mpo', '.heic', '.heif']
    fileDlg = QFileDialog(parent)
    fileDlg.setWindowModality(Qt.WindowModality.ApplicationModal)
    selectedFile, _ = fileDlg.getOpenFileNames(
        parent,
        judul,
        downloadsPath,
    )
    if selectedFile:
        validFiles = [f for f in selectedFile
                      if os.path.splitext(f)[1].lower() in validExt]
        if validFiles:
            return validFiles
        return None
    return None

def chooseFolder(parent, judul:str):
    """Buat munculin dialog explorer memilih folder aja (file dihidden)"""
    downloadsPath = QStandardPaths.writableLocation(
        QStandardPaths.DownloadLocation
    )
    fileDlg = QFileDialog(parent)
    fileDlg.setWindowModality(Qt.WindowModality.ApplicationModal)
    fileDlg.getExistingDirectoryUrl
    folderPath = fileDlg.getExistingDirectory(
        parent,
        judul,
        downloadsPath,
        QFileDialog.Option.ShowDirsOnly
    )

    if folderPath:
        return folderPath
    return None

def humanReadableSize(fileSize):
    """Konversi nilai desimal file menjadi readable untuk manusia"""
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    if fileSize == 0:
        return "0 B"

    i = min(int(math.log(abs(fileSize), 1024)), len(units)-1)
    return f"{fileSize / (1024**i):.2f} {units[i]}"

######### Custom Class For Qt6 Apps###########
class ImgVerifyWorker(QThread):
    """Worker class async untuk memverifikasi file foto pada halaman sample foto"""
    imgSuccess = Signal(QImage, str, str, float)
    imgError = Signal(str)

    def __init__(self, imgPath):
        super().__init__()
        self.imgPath = imgPath
        self.qtSupportedFormat = ['JPG', 'JPEG', 'PNG', 'WEBP']
        self.qtSupportedExt = ['.jpg', '.jpeg', '.png', '.webp']

    def run(self):
        """Fungsi utama buat memverifikasi file foto"""
        try:
            fileExt = None
            fileFormat = None
            imgSize = 0.00
            qImage = None

            qFile = QFile(self.imgPath)
            if not qFile.open(QIODevice.OpenModeFlag.ReadOnly):
                self.imgError.emit(f"Gagal membuka file: {self.imgPath}")
            imByteArray = qFile.readAll()
            qFile.close()
            qFile.deleteLater()
            imPtr = imByteArray.data()

            imgSize = os.path.getsize(self.imgPath)
            fileExt = os.path.splitext(self.imgPath)[1].lower()
            bufferIm = io.BytesIO(imPtr)

            imgPtr = Image.open(bufferIm)
            fileFormat = imgPtr.format
            imgPtr.verify()
            imgPtr.close()

            if fileExt not in self.qtSupportedExt and fileFormat not in self.qtSupportedFormat:
                imgPtr = Image.open(self.imgPath)
                qImage = ImageQt(imgPtr)

            else:
                qImage = QImage(self.imgPath)

            if qImage.isNull():
                self.imgError.emit("Qt Gagal Memuat Gambar (format file tidak didukung)")

            self.imgSuccess.emit(qImage, fileExt, fileFormat, imgSize)

        except (Image.DecompressionBombWarning, Image.DecompressionBombError) as e:
            self.imgError.emit(f"File gambar ditolak karena merupakan virus Decompression Bomb. [Kode Error: {e}]")
        
        except Exception as e:
            self.imgError.emit(f"File rusak atau bukan file gambar yang valid. [Kode Error: {e}]")

class TableAlignDelegate(QStyledItemDelegate):
    """Class untuk mengatur alignment tabel QTableView (bukan QSqlTableModel)"""
    def __init__(self, align=Qt.AlignmentFlag.AlignLeft, parent=None):
        super().__init__(parent)
        self.alignment = align

    def initStyleOption(self, option, index):
        super().initStyleOption(option, index)
        option.displayAlignment = self.alignment

class InterpretTableDelegate(QStyledItemDelegate):
    """Menginterpretasikan angka pada tabel SQL agar lebih mudah dipahami oleh manusia"""
    def __init__(self, align=Qt.AlignmentFlag.AlignCenter, parent=None):
        super().__init__(parent)
        self.alignment = align

    def displayText(self, value, locale):
        fileStatusMap = {
            0: "?", 1: "✔", 2: "✘"
        }
        return fileStatusMap.get(value, "Unsigned")

    def initStyleOption(self, option, index):
        super().initStyleOption(option, index)
        option.displayAlignment = self.alignment

class FileSizeTableDelegate(QStyledItemDelegate):
    def __init__(self, align=Qt.AlignmentFlag.AlignCenter, parent=None):
        super().__init__(parent)
        self.alignment = align

    def displayText(self, value, locale):
        return humanReadableSize(value)

    def initStyleOption(self, option, index):
        super().initStyleOption(option, index)
        option.displayAlignment = self.alignment

class SingleInstance(QApplication):
    """Buat memastikan hanya satu instance aplikasi yang berjalan dalam satuan waktu, scalable"""
    def __init__(self, argv):
        super().__init__(argv)
        self.server = None
        self.isRunning = False

        socket = QLocalSocket()
        socket.connectToServer(APPID)
        if socket.waitForConnected(100):
            socket.write(b"APP_ALREADY_RUNNING")
            socket.flush()
            socket.waitForBytesWritten(100)
            socket.disconnectFromServer()
            self.isRunning = True
            return

        self.server = QLocalServer()
        if not self.server.listen(APPID):
            self.isRunning = True
            return
        self.server.newConnection.connect(self.onNewInstanceResponse)

    def onNewInstanceResponse(self):
        conn = self.server.nextPendingConnection()
        if not conn:
            return
        conn.waitForReadyRead(100)
        data = bytes(
            conn.readAll()
        ).decode(errors="ignore")
        if data.strip() == "APP_ALREADY_RUNNING":
            WM_.allWindow[WM_.activeWindowKey].showNormal()
            WM_.allWindow[WM_.activeWindowKey].raise_()
            WM_.allWindow[WM_.activeWindowKey].activateWindow()

    def cleanSocket(self):
        if self.server:
            self.server.removeServer(APPID)
            self.server.close()

class TableViewDragnDropFilter(QObject):
    """Filter biar QTableView bisa accept dropEvent File/Folder"""
    def __init__(self, tView:QTableView, 
                 tModel:QSqlTableModel, 
                 dbPassthrought:backend.QNativeFileDatabase, 
                 type:Literal['File', 'Folder'], parent=None):
        super().__init__(parent)
        self.table = tView
        self.model = tModel
        self.sqlDb = dbPassthrought
        self.filterType = type
        self.validExt = {'.jpg', '.jpeg', '.png', '.webp', 'mpo', '.heic', '.heif'}

    def eventFilter(self, watched, event):
        if watched == self.table:
            if event.type() == QEvent.Type.DragEnter:
                if event.mimeData().hasUrls():
                    event.acceptProposedAction()
                    return True

            elif event.type() == QEvent.Type.Drop:
                bulkInsertData = []
                if event.mimeData().hasUrls():
                    if self.filterType == 'File':
                        for url in event.mimeData().urls():
                            hasil = self.sqlDb.selectQuery(querySQL="SELECT fileDir from fileJobTable")
                            existsFile = {file[0] for file in hasil}

                            droppedFile = os.path.normpath(url.toLocalFile())
                            fileExt = os.path.splitext(droppedFile)[1].lower()

                            if droppedFile not in existsFile and fileExt in self.validExt and os.path.isfile(droppedFile):
                                bulkInsertData.append((os.path.basename(droppedFile), droppedFile, fileExt))

                        if bulkInsertData:
                            self.sqlDb.executeQuery(
                                querySQL="INSERT INTO newFileTable(fileName, fileDir, fileExt) VALUES (?,?,?)",
                                params=bulkInsertData, isMultipleParams=True
                            )

                    elif self.filterType == 'Folder':
                        for url in event.mimeData().urls():
                            hasil = self.sqlDb.selectQuery(querySQL="SELECT folderPath FROM newFolderTable")
                            existsFolder = {folder[0] for folder in hasil}

                            droppedFolder = os.path.normpath(url.toLocalFile())
                            folderName = os.path.basename(droppedFolder)

                            if droppedFolder not in existsFolder and os.path.isdir(droppedFolder):
                                bulkInsertData.append((folderName, droppedFolder))

                        if bulkInsertData:
                            self.sqlDb.executeQuery(
                                querySQL="INSERT INTO newFolderTable(folderName, folderPath) VALUES (?,?)",
                                params=bulkInsertData, isMultipleParams=True
                            )
                    self.model.select()
                    event.acceptProposedAction()
                    return True
        return False

class LineEditDragnDropFolder(QObject):
    """Filter supaya user bisa drag and drop folder ke line edit"""
    def __init__(self, lineEdit, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.lineEdit = lineEdit
        self.defaultSavePath = os.path.join(os.environ["USERPROFILE"], "Downloads")

    def eventFilter(self, watched, event):
        if watched == self.lineEdit:
            if event.type() == QEvent.Type.DragEnter:
                if event.mimeData().hasUrls():
                    event.acceptProposedAction()
                    return True

            elif event.type() == QEvent.Type.Drop:
                if event.mimeData().hasUrls():
                    lokasiSimpan = os.path.normpath(event.mimeData().urls()[0].toLocalFile())
                    if os.path.isdir(lokasiSimpan):
                        self.lineEdit.setText(f"{lokasiSimpan}")
                        if lokasiSimpan != self.defaultSavePath:
                            self.lineEdit.setToolTip("")

                    else:
                        MM_.showMsg(self.parent, "Ups, ada kesalahan",
                                    "Folder yang kamu pilih harus merupakan folder (bukan file). Silahkan coba lagi!",
                                    QMessageBox.Icon.Information, QMessageBox.StandardButton.Ok)
                    event.acceptProposedAction()
                    return True
        return False

class SaberButtonFilter(QObject):
    """Filter khusus untuk pushbutton agar ikonnya bisa berubah jadi ikon gradien saat dihover"""
    def __init__(self, saberPButton, parent=None):
        super().__init__(parent)
        self.saberPButton = saberPButton
        self.hoverType = {QEvent.Type.HoverEnter: 1,
                          QEvent.Type.HoverLeave: 0}

    def eventFilter(self, watched, event):
        if watched in self.saberPButton:
            if event.type() in list(self.hoverType.keys()):
                watched.setIcon(QIcon(self.saberPButton[watched][self.hoverType[event.type()]]))
                watched.setIconSize(QSize(30,30))
                return True
            return False
        return False

class LineEditDragnDropFile(QObject):
    """Filter khusus untuk PCompressSampleTest supaya QLineEdit bisa
    menerima drop berupa file gambar"""
    def __init__(self, lineEdit, mainApp):
        super().__init__(mainApp)
        self.mainApp = mainApp
        self.watchedLineEdit = lineEdit
        self.validExt = {'.jpg', '.jpeg', '.png', '.webp', 'mpo', '.heic', '.heif'}

    def eventFilter(self, watched, event):
        if watched == self.watchedLineEdit:
            if event.type() == QEvent.Type.DragEnter:
                if event.mimeData().hasUrls():
                    event.acceptProposedAction()
                    return True

            elif event.type() == QEvent.Type.Drop:
                if event.mimeData().hasUrls():
                    filePath = os.path.normpath(event.mimeData().urls()[0].toLocalFile())
                    currentFilePath = self.watchedLineEdit.text()
                    if filePath != currentFilePath and os.path.splitext(filePath)[1].lower() in self.validExt and os.path.isfile(filePath):
                        self.watchedLineEdit.setText(filePath)
                        self.mainApp.processBeforeImage()

                    else:
                        MM_.showMsg(self.mainApp, "Oops... Ada Kesalahan", "Ada beberapa potensi kesalahan:\n1. File yang Anda pilih sama dengan file sebelumnya\n2. Ekstensi file tidak didukung\n3. File tidak ada\nSilahkan verifikasi ulang ya!",
                                    QMessageBox.Icon.Information, QMessageBox.StandardButton.Ok)
                    event.acceptProposedAction()
                    return True
        return super().eventFilter(watched, event)

class GraphicsViewScale(QObject):
    """Filter supaya Graphics View yang berisi objek apapun bisa diresize pakai mouse"""
    def __init__(self, graphicsView, parent=None):
        super().__init__(parent)
        self.currentGraphicsView = graphicsView
        self.minScale = 0.01
        self.maxScale = 100.0 

    def manualZoomIn(self):
        """Fungsi untuk melakukan zoom in pada graphics view menggunakan tombol"""
        zoomFactor = 1.1
        currentScale = self.currentGraphicsView.transform().m11()

        if currentScale * zoomFactor > self.maxScale:
            zoomFactor = self.maxScale / currentScale
        self.currentGraphicsView.scale(zoomFactor, zoomFactor)

    def manualZoomOut(self):
        """Fungsi untuk melakukan zoom out pada graphics view menggunakan tombol"""
        zoomFactor = 1/1.1
        currentScale = self.currentGraphicsView.transform().m11()

        if currentScale * zoomFactor < self.minScale:
            zoomFactor = self.minScale / currentScale
        self.currentGraphicsView.scale(zoomFactor, zoomFactor)

    def eventFilter(self, watched, event):
        if watched == self.currentGraphicsView:
            if event.type() == QEvent.Type.Wheel:
                delta = event.angleDelta().y()
                if delta == 0:
                    return False
                
                zoomFactor = math.pow(1.2, delta/120.0)
                currentScale = self.currentGraphicsView.transform().m11()
                newScale = currentScale*zoomFactor

                if newScale < self.minScale:
                    zoomFactor = self.minScale / currentScale
                elif newScale > self.maxScale:
                    zoomFactor = self.maxScale / currentScale
                self.currentGraphicsView.scale(zoomFactor, zoomFactor)
                return True
            return False
        return super().eventFilter(watched, event)

class MessageBoxManager:
    """Message Box Manager Instance
    Each msgbox must be started with this code"""
    def __init__(self):
        self.activeBox: dict[str, QMessageBox] = {}
    
    def showMsg(self, parent,
                title, text, icon:QMessageBox.Icon=QMessageBox.Icon.Information,
                buttons:QMessageBox.StandardButton=QMessageBox.StandardButton.Ok):
        """Tampilkan messagebox dengan modular tanpa mengalami dua message box yang same instance"""
        def cleanUp(key:str, box:QMessageBox):
            if self.activeBox.get(key, None) == box:
                self.activeBox.pop(key, box)

        existing = self.activeBox.get(title, None)
        if existing != None:
            existing.raise_()
            existing.activateWindow()
            existing.showNormal()
            return existing.result()

        else:
            msgBox = QMessageBox(parent)
            msgBox.setWindowTitle(title)
            msgBox.setText(text)
            msgBox.setIcon(icon)
            msgBox.setStandardButtons(buttons)
            msgBox.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
            self.activeBox[title] = msgBox
            msgBox.finished.connect(lambda: cleanUp(title, msgBox))
            return msgBox.exec()

class WindowManager:
    """Window Manager Instance"""
    def __init__(self):
        self.allWindow = {}
        self.activeWindowKey = None

    def openWindow(self, wClass, *args, **kwargs):
        self.activeWindowKey = wClass
        if wClass not in self.allWindow:
            self.allWindow[wClass] = wClass(*args, **kwargs)

        window = self.allWindow[wClass]
        window.show()
        window.raise_()
        window.activateWindow()
        return window

    def closeWindow(self, wClass):
        if wClass in self.allWindow:
            self.allWindow[wClass].deleteLater()
            try:
                shiboken6.delete(self.allWindow[wClass])
            except RuntimeError as e:
                MM_.showMsg(None, "C++ Object Error", f"{e}",
                QMessageBox.Icon.Critical, QMessageBox.StandardButton.Ok)
                pass
            del self.allWindow[wClass]
            gc.collect()

######## Window Class GUI #########
class HomeScreen(QMainWindow, MainWindow.Ui_MainWindow):
    def __init__(self):
        """Initialize the Window as QMainWindow"""
        super().__init__()
        self.setupUi(self)
        #### CONST For Icon ####
        self.saberPButton = {self.addJob: [':/hs_addJobIcon0', ':/hs_addJobIcon1'],
                             self.deleteSelected: [':/hs_deleteSelected0', ':/hs_deleteSelected1'],
                             self.cancelDeleteSelected: [':/hs_cancelDeleteSelected0', ':/hs_cancelDeleteSelected1'],
                             self.startVerify: [':/hs_startVerify0', ':/hs_startVerify1'],
                             self.compressSettings: [':/hs_compressSettings0', ':/hs_compressSettings1'],
                             self.startCompress: [':/hs_startCompress0', ':/hs_startCompress1'],
                             self.revealFile: [':/hs_revealFile0', ':/hs_revealFile1'],
                             self.reloadTable: [':/hs_reloadTable0', ":/hs_reloadTable1"]}
        self.appIcon = ':/ai_appDefaultIcon'
        self.treeModelIcon = {
            ":/tvp_daftarUtama": [":/tvp_fotoBaru", ":/tvp_siapDiproses", ":/tvp_selesaiDiproses"],
            ":/tvp_daftarTerhapus": [":/tvp_fotoDitolak", ":/tvp_batalDiproses"]
        }

        #### Global Const - Accessible For Anything ####
        self.appFullPath = sys.executable if getattr(sys, 'frozen', False) else __file__
        self.appPathJustDir = os.path.dirname(self.appFullPath) 

        #### CONST For Tree View Page Navigator ####
        self.treeModelItem = {
            "Daftar Utama": ["Foto Baru", "Siap Diproses", "Selesai Diproses"],
            "Daftar Terhapus": ["Foto Ditolak", "Batal Diproses"]
        }
        self.treeModel = QStandardItemModel(self)
        self.pageNavRoot = self.treeModel.invisibleRootItem()

        #### Const For SQL Database ####
        self.sqlDb = backend.QNativeFileDatabase()
        #### Const For User Personalization .json ####
        self.userPersonalization = backend.UserPersonalization(self.appPathJustDir)
        #### Const For Start On Boot ####
        self.startOnBoot = backend.QNativeBootStart(self.appFullPath)
        #### Const For Windows API ecoQOS ####
        self.ecoQOS = backend.ecoQOS()

        #### CONST For SQL Table Model ####
        self.currentRowClicked = None
        self.currentTableModel = 0
        self.sqlTableModel = QSqlTableModel(self, db=self.sqlDb.fileDatabase)
        self.sqlTableModel.setEditStrategy(QSqlTableModel.EditStrategy.OnManualSubmit)
        self.allTableModel = {
            0: allTableModelStruct(name="fileJobTable", init_delegate=self.fileJobTableDelegateInit,
                                   enabledButton=[self.addJob, self.deleteSelected, self.startVerify, self.revealFile], 
                                   disabledButton=[self.cancelDeleteSelected, self.startCompress, self.compressSettings]),
            1: allTableModelStruct(name="verifyFileTable", init_delegate=self.verifyFileTableDelegateInit,
                                   enabledButton=[self.deleteSelected, self.startCompress, self.compressSettings, self.revealFile],
                                   disabledButton=[self.addJob, self.cancelDeleteSelected, self.startVerify]),
            2: allTableModelStruct(name="compressedFileTable", init_delegate=self.compressedFileTableDelegateInit,
                                   enabledButton=[self.revealFile, self.deleteSelected],
                                   disabledButton=[self.addJob, self.cancelDeleteSelected, self.startVerify, self.startCompress, self.compressSettings]),
            3: allTableModelStruct(name="photoRejectedTable", init_delegate=self.photoRejectedTableDelegateInit,
                                   enabledButton=[self.deleteSelected, self.revealFile],
                                   disabledButton=[self.addJob, self.cancelDeleteSelected, self.startVerify, self.startCompress, self.compressSettings]),
            4: allTableModelStruct(name="photoCancelledTable", init_delegate=self.photoCancelledTableDelegateInit,
                                   enabledButton=[self.cancelDeleteSelected, self.revealFile, self.deleteSelected],
                                   disabledButton=[self.addJob, self.startVerify, self.startCompress, self.compressSettings])
        }

        #### Const For Table Headers and Delegate ####
        self.fotoBaruTableHeader = {"No.": 30, "Nama File": 90, "Lokasi File": 250, "Ekstensi File": 80}
        self.verifyFileTableHeader = self.fotoBaruTableHeader | {"Format File": 75, "Dukungan File": 85, "Integritas File": 85, "File Aman": 65,"Ukuran Awal": 85}
        self.compressedFileTableHeader = self.verifyFileTableHeader | {"Ukuran Akhir": 75, "Penghematan": 85, "Status":70, "Lokasi Simpan": 250, "Dihapus": 70}
        self.photoRejectedTableHeader = self.fotoBaruTableHeader | {"Format File": 75, "Dukungan File": 85, "Integritas File": 85, "File Aman": 65, "Tanggal Ditolak": 100}
        self.photoCancelledTableHeader = self.fotoBaruTableHeader | {"Tanggal Dihapus": 100}
        self.allTableHeader = [self.fotoBaruTableHeader, self.verifyFileTableHeader, self.compressedFileTableHeader,
                               self.photoRejectedTableHeader, self.photoCancelledTableHeader]

        self.delegateTableLeftAlign = TableAlignDelegate(Qt.AlignmentFlag.AlignLeft, self)
        self.delegateTableCenterAlign = TableAlignDelegate(Qt.AlignmentFlag.AlignCenter, self)
        self.delegateFileSize = FileSizeTableDelegate(Qt.AlignmentFlag.AlignCenter, self)
        self.delegateTableInterpret = InterpretTableDelegate(Qt.AlignmentFlag.AlignCenter, self)

        #### CONST FOR showInfo/bringQuestion Between different currentTableModel ####
        self.msgDeleteSelectedRow = ("Anda yakin ingin menghapus file ini dari daftar file? File asli Anda tidak akan terhapus dan file ini akan masuk ke dalam daftar 'Batal Diproses'", 
                                     "File ini telah diverifikasi dan siap untuk dikompresi. Anda tetap ingin menghapusnya?", 
                                     "Dialog konfirmasi akan terbuka untuk mengonfirmasi tindakan ini!", 
                                     "Foto ini telah ditolak sistem dan tidak dapat diproses lebih lanjut. Ingin menghapusnya dari daftar file? File asli Anda tidak akan terhapus.", 
                                     "Anda yakin untuk menghapus permanen file ini dari daftar file? File asli Anda tidak akan terpengaruh.")

        #### CONST FOR Universal Async Paralelism Process ####
        self.numWorkers = 0
        self.pool = None
        self.heavyThreadLoaderStatus = 0
        
        #### CONST FOR Verify File Async Process ####
        self.verifyFileIPC = Queue()
        self.timerCheckVFIPC = QTimer(self)
        self.timerUpdateVerifyTable = QTimer(self)
        self._bufferVerifikasiFile = []
        self.doneVerifyCount = 0
        self.verifyFileCount = 0

        #### CONST FOR Compress File Async Process ####
        self.compressFileIPC = Queue()
        self.timerCheckCompressIPC = QTimer(self)
        self.timerUpdateCompressTable = QTimer(self)
        self._bufferCompressFile = []
        self.doneCompressionCount = 0
        self.compressionFileCount = 0

        #### CONST FOR HEAVY THREAD LOADER ####
        self.allProgressWidget = (self.runningProgress, self.runningProgressBar,
                                  self.RunningProgressCaption)
        self.intensiveLoadTable = False
        self.allAsyncTimer = {1: [self.timerCheckVFIPC, self.timerUpdateVerifyTable],
                              2: [self.timerCheckCompressIPC, self.timerUpdateCompressTable]}
        self.allTimerTick = (100, 1000)

        #### CONST The Table ####
        self.universalTableView.setModel(self.sqlTableModel)
        self.universalTableView.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.universalTableView.verticalHeader().setVisible(False)

        #### CONST the Window ####
        self.setWindowIcon(QIcon(self.appIcon))
        self.setWindowTitle("Kompresi Gambar")

        #### CONST SaberPushButton ####
        self.saberButtonFiler = SaberButtonFilter(self.saberPButton, self)

        #### CONST Tree Page Navigator ####
        self.pageNavigator.setModel(self.treeModel)
        self.pageNavigator.setExpandsOnDoubleClick(True)
        self.pageNavigator.setItemsExpandable(True)
        self.pageNavigator.setHeaderHidden(True)
        self.pageNavigator.setEditTriggers(QTreeView.EditTrigger.NoEditTriggers)

        #### CONST For QAction Performa ####
        self.perfSettings = {0: [self.cpuThreadAuto, self.cpuThreadUserSet],
                        1: [self.autoStartOff, self.autoStartOn]}
        
        #### CONST For System Tray ####
        self.systemTray = QSystemTrayIcon(self)
        self.allTrayIcon = [":/hs_addJobIcon1", ":/hs_compressSettings1",
                            ":/hs_startVerify1", ":/hs_startCompress1",
                            ":/st_showApp", ":/st_closeApp", ":/st_aboutApp"]

        #### INIT FIRST START ####
        self.initSaberPushButton()
        self.initTreePageNavigator()
        self.initAsyncService()
        self.changePage("Foto Baru", 0)
        self.initUserSettings()
        self.initSystemTray()

        #### SIGNAL AND SLOT for Page Navigator ####
        self.pageNavigator.clicked.connect(self.pageNavigatorClicked)

        #### SIGNAL AND SLOT FOR startVerifyFile
        self.timerUpdateVerifyTable.timeout.connect(self.forceUpdateTable)
        self.timerCheckVFIPC.timeout.connect(self.checkQueueVerifyFile)

        #### SIGNAL AND SLOT FOR startCompression
        self.timerUpdateCompressTable.timeout.connect(self.forceUpdateTable)
        self.timerCheckCompressIPC.timeout.connect(self.checkQueueStartCompression)

        #### SIGNAL AND SLOT for QAction::Performance Settings ####
        self.cpuThreadAuto.triggered.connect(self.cpuSetBySystem)
        self.cpuThreadUserSet.triggered.connect(self.cpuSetByUser)

        #### SIGNAL AND SLOT for QAction::autoStart Settings #####
        self.autoStartOn.triggered.connect(self.enableAutoStart)
        self.autoStartOff.triggered.connect(self.disableAutoStart)

        #### SIGNAL AND SLOT for QAction::minimkan ke baki ####
        self.actionMinimkan_Aplikasi_ke_Baki.triggered.connect(self.systemTraySettings)

        #### SIGNAL AND SLOT for QAction::aboutApp ####
        self.actionTentang_Aplikasi.triggered.connect(self.aboutApp)

        #### SIGNAL AND SLOTS FOR TOP BAR PushButton ####
        self.addJob.clicked.connect(self.openAddJobWindow)
        self.deleteSelected.clicked.connect(self.deleteSelectedRow)
        self.cancelDeleteSelected.clicked.connect(self.cancelDelete)
        self.startVerify.clicked.connect(self.startVerifyFile)
        self.compressSettings.clicked.connect(self.openCompressSettings)
        self.startCompress.clicked.connect(self.startCompression)
        self.revealFile.clicked.connect(self.revealFileOnFE)
        self.reloadTable.clicked.connect(lambda: self.forceUpdateTable(isManuallyCalled=True))

        #### SIGNAL & SLOTS FOR UNIVERSALTABLEVIEW ####
        self.universalTableView.clicked.connect(self.universalTableRowClicked)

    ##### INIT CODE - function #####
    def initTreePageNavigator(self):
        """prepare page navigator berbentuk tree view"""
        for (ortu, anakanak), (ikonOrtu, ikonAnakAnak) in zip(
            self.treeModelItem.items(), self.treeModelIcon.items()
        ):
            headTree = QStandardItem(ortu)
            headTree.setIcon(QIcon(ikonOrtu))
            self.pageNavRoot.appendRow([headTree])
            for anak, ikonAnak in zip(anakanak, ikonAnakAnak):
                anakOrtu = QStandardItem(anak)
                anakOrtu.setIcon(QIcon(ikonAnak))
                headTree.appendRow([anakOrtu])

    def initUserSettings(self):
        """Prepare pengaturan pengguna"""
        userThreadPref = self.userPersonalization.getUserConfig("perfSettings",0)
        autoStart = self.userPersonalization.getUserConfig("autoStart", 0)
        minimizeTray = self.userPersonalization.getUserConfig('minimizeTray',0)
        for key, qActList in self.perfSettings.items():
            for qAct in qActList:
                qAct.setChecked(False)

            if key == 0:
                qActList[userThreadPref].setChecked(True)
            elif key == 1:
                qActList[autoStart].setChecked(True)

        if minimizeTray == 1:
            self.actionMinimkan_Aplikasi_ke_Baki.setChecked(True)
        else:
            self.actionMinimkan_Aplikasi_ke_Baki.setChecked(False)

        self.numWorkers = max(1, cpu_count()-2) if self.userPersonalization.getUserConfig("perfSettings",0) == 0 else self.userPersonalization.getUserConfig("perfSettings",1)

    def initSaberPushButton(self):
        """prepare tombol supaya bisa menyala saat dihover"""
        for key, listOfDir in self.saberPButton.items():
            key.installEventFilter(self.saberButtonFiler)
            key.setIcon(QIcon(listOfDir[0]))
            key.setIconSize(QSize(30,30))

    def initAsyncService(self):
        """Siapkan fitur untuk menampilkan proses async (progress bar dan kawan kawan)"""
        self.runningProgressBar.setValue(0)
        for qObject in self.allProgressWidget:
            qObject.setVisible(False)
    
    def initSystemTray(self):
        """Fungsi untuk mempersiapkan struktur tampilan
        baki sistem"""
        self.systemTray.setIcon(QIcon(self.appIcon))
        self.systemTray.activated.connect(self.systemTrayActivationSignal)
        self.systemTray.setToolTip("Halo, saya masih disini. Klik ikon sekali untuk membuka aplikasi!")

        trayMenu = QMenu()
        addFile = QAction("Tambah File atau Folder", self)
        addFile.triggered.connect(self.openAddJobWindow)

        startVerify = QAction("Verifikasi File", self)
        startVerify.triggered.connect(self.startVerifyFile)

        compressSettings = QAction("Pengaturan Kompresi", self)
        compressSettings.triggered.connect(self.openCompressSettings)

        startCompress = QAction("Mulai Kompresi", self)
        startCompress.triggered.connect(self.startCompression)

        showApp = QAction("Buka Aplikasi", self)
        showApp.triggered.connect(self.showApps)

        closeApp = QAction("Tutup Aplikasi", self)
        closeApp.triggered.connect(lambda: self.closeWindow(forceClose=True))

        aboutApp = QAction("Tentang Aplikasi", self)
        aboutApp.triggered.connect(self.aboutApp)

        allAction = [addFile, startVerify, compressSettings, startCompress,
                    showApp, closeApp, aboutApp]
        for i, icon in enumerate(self.allTrayIcon):
            allAction[i].setIcon(QIcon(icon))
            if i in (3,5):
                trayMenu.addSeparator()
            trayMenu.addAction(allAction[i])

        self.systemTray.setContextMenu(trayMenu)
    
    #####=====================APPS INTERNAL FUNCTION=========================######
    #####===================== FUNGSI UNTUK NAVIGASI HALAMAN =========================#####
    def changePage(self, pageTitle, page:Literal[0,1,2,3,4]):
        """Function for change current page (pageNavigator, tablemodel, and button)"""
        pageNavFocusIndex = self.treeModel.match(self.treeModel.index(0,0), Qt.ItemDataRole.DisplayRole,
                                                 pageTitle, 1, Qt.MatchFlag.MatchRecursive | Qt.MatchFlag.MatchExactly)
        if pageNavFocusIndex:
            targetIndex = pageNavFocusIndex[0]
            parent = targetIndex.parent()
            while parent.isValid():
                self.pageNavigator.expand(parent)
                parent = parent.parent()
            self.pageNavigator.expand(targetIndex)
            self.pageNavigator.setCurrentIndex(targetIndex)

        self.currentTableModel = page
        tableStruct = self.allTableModel[self.currentTableModel]
        self.universalTableView.setModel(None)
        self.sqlTableModel.clear()
        self.sqlTableModel.setTable(tableStruct.name)
        self.universalTableView.setModel(self.sqlTableModel)
        tableStruct.init_delegate()
        self.forceUpdateTable(isManuallyCalled=True)

        for i, (header, colWidth) in enumerate(self.allTableHeader[self.currentTableModel].items()):
            self.sqlTableModel.setHeaderData(i, Qt.Orientation.Horizontal, header)
            self.universalTableView.setColumnWidth(i, colWidth)

        for targetButton, status in [(tableStruct.enabledButton, True), (tableStruct.disabledButton, False)]:
            for button in targetButton:
                button.setEnabled(status)

    def pageNavigatorClicked(self, index:QModelIndex):
        """Merespons ketika pengguna menekan tree page navigator untuk berpindah halaman"""
        itemText = index.data()
        pageIndexConst = 0
        pageIndex = None
        for _, child in self.treeModelItem.items():
            if itemText in child:
                pageIndex = pageIndexConst + child.index(itemText)
            else:
                pageIndexConst += 3
        if pageIndex != None:
            self.changePage(itemText, pageIndex)

    def universalTableRowClicked(self, index):
        """Respons ketika pengguna menekan pada row spesifik"""
        self.currentRowClicked = index.row()

    #####====================== FUNGSI KHUSUS DI QAction (CPU Settings) ========================#####
    def cpuSetBySystem(self):
        """Jumlah CPU diset oleh sistem"""
        self.cpuThreadAuto.setChecked(False)
        self.userPersonalization.editUserConfig('perfSettings',0,0)
        self.userPersonalization.editUserConfig('perfSettings',1,0)
        self.initUserSettings()
        
    def cpuSetByUser(self):
        """Ketika pengguna mau set penggunaan CPUnya sendiri"""
        self.cpuThreadUserSet.setChecked(False)
        MM_.showMsg(self, "Peringatan Di Awal","Pengaturan ini berpengaruh terhadap performa aplikasi dan stabilitas sistem Anda. Harap ubah dengan hati-hati!",
                    QMessageBox.Icon.Question, QMessageBox.StandardButton.Ok)
        cpuSetWindow = WM_.openWindow(CPUSettings, self.userPersonalization)
        cpuSetWindow.doneAction.connect(self.initUserSettings)

    def systemTraySettings(self):
        """Mengatur apakah user mau kalau aplikasi disleep ke system tray"""
        self.actionMinimkan_Aplikasi_ke_Baki.setChecked(False)
        minimizeTray = self.userPersonalization.getUserConfig('minimizeTray',0)
        if minimizeTray == 0:
            jawaban = MM_.showMsg(self, "Minimkan Ke Baki",
                                    "Setelah Anda menekan tombol [Close] pada jendela, aplikasi akan diminimkan ke baki sistem (system tray) untuk masuk ke dalam mode hemat daya secara perlahan alih-alih tertutup. Dengan demikian, aplikasi akan terbuka lebih cepat saat Anda ingin memakainya lagi. Ingin melanjutkan?",
                                    QMessageBox.Icon.Information, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if jawaban == QMessageBox.Yes:
                self.userPersonalization.editUserConfig('minimizeTray', 0, 1)
                self.initUserSettings()

        elif minimizeTray == 1:
            self.userPersonalization.editUserConfig('minimizeTray', 0,0)
            self.initUserSettings()

    #####===================== FUNGSI KHUSUS DI QAction (Auto Start) =============================######
    def enableAutoStart(self):
        """Menjalankan auto start"""
        self.autoStartOn.setChecked(False)
        self.startOnBoot.enableAutoStart()
        self.userPersonalization.editUserConfig('autoStart', 0, 1)
        self.initUserSettings()
    
    def disableAutoStart(self):
        """Matikan auto start"""
        self.autoStartOff.setChecked(False)
        self.startOnBoot.disableAutoStart()
        self.userPersonalization.editUserConfig('autoStart', 0, 0)
        self.initUserSettings()
    
    def showApps(self):
        """Tunjukkan kembali aplikasi yang diminimkan ke baki sistem"""
        try:
            self.ecoQOS.setPowerMode(1)
        except Exception as e:
            MM_.showMsg(self, "Terjadi Kesalahan - API Windows",
                        f"{e}", QMessageBox.Icon.Warning, QMessageBox.StandardButton.Ok)
        self.show()
        self.raise_()
    
    def systemTrayActivationSignal(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            if not self.isVisible():
                self.showApps()

            else:
                try:
                    self.ecoQOS.setPowerMode(0)
                except Exception as e:
                    MM_.showMsg(self, "Terjadi Kesalahan - API Windows",
                                f"{e}", QMessageBox.Icon.Warning,
                                QMessageBox.StandardButton.Ok)
                self.hide()

        elif reason == QSystemTrayIcon.ActivationReason.DoubleClick:
            self.closeWindow(forceClose=True)

    #####===================== FUNGSI KHUSUS DI QAction (Tentang Aplikasi) ==========================#####
    def aboutApp(self):
        """Buka laman tentang aplikasi"""
        _aboutApp = WM_.openWindow(TentangAplikasi)
    
    #####=========================== FUNGSI TOMBOL NEON (DIURUTKAN) =================================#####
    #####=========================== FUNGSI TOMBOL TAMBAH FILE/FOLDER ===============================#####
    def openAddJobWindow(self):
        """Membuka jendela Add Job Window dan menambahkan trigger doneAction"""
        _w = WM_.openWindow(PilihFileAtauFolder, self.sqlDb)
        _w.doneAction.connect(self.closeAddJobWindow)

    def closeAddJobWindow(self):
        """Trigger doneActionnya untuk memindahkan data dan reset table seamlessly"""
        allQ = ["INSERT INTO fileJobTable(fileName, fileDir, fileExt) SELECT fileName, fileDir, fileExt FROM newFileTable",
                "DELETE FROM newFolderTable", "DELETE FROM newFileTable"]
        for i, query in enumerate(allQ):
            self.sqlDb.executeQuery(query)
            if i == 1:
                self.sqlTableModel.select()

    #####=========================== FUNGSI TOMBOL TONG SAMPAH ===============================#####
    def deleteSelectedRow(self):
        """Saat pengguna menekan row dan memencet delete"""
        if self.currentRowClicked != None:
            jawaban = MM_.showMsg(self, "Konfirmasi", self.msgDeleteSelectedRow[self.currentTableModel],
                                    QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if jawaban == QMessageBox.Yes:
                tableRecord = self.sqlTableModel.record(self.currentRowClicked)
                if self.currentTableModel in (0,1):
                    currentFileDir = tableRecord.value("fileDir")
                    self.sqlDb.executeQuery(
                        querySQL=f"INSERT INTO photoCancelledTable(fileName, fileDir, fileExt) SELECT fileName, fileDir, fileExt FROM {self.allTableModel[self.currentTableModel].name} WHERE fileDir = ?",
                        params=[currentFileDir]
                    )
                    self.sqlDb.executeQuery(
                        querySQL=f"UPDATE photoCancelledTable SET dateDeleted = ? WHERE fileDir = ?",
                        params=[datetime.now().strftime("%d/%m/%Y %H:%M:%S"), currentFileDir]
                    )
                    self.sqlTableModel.removeRow(self.currentRowClicked)
                    self.sqlTableModel.submitAll()

                elif self.currentTableModel == 2:
                    _ow = WM_.openWindow(KonfirmasiHapusHasil, tableRecord, self.sqlDb)

            self.currentRowClicked = None
            self.universalTableView.clearSelection()
            self.universalTableView.clearFocus()
            self.forceUpdateTable(True)
    
    #####=================================== FUNGSI TOMBOL RECYCLE =================================#####
    def cancelDelete(self):
        """Saat pengguna menekan row dan memencet cancel delete (file restored)"""
        if self.currentRowClicked != None:
            currentFileDir = self.sqlTableModel.record(self.currentRowClicked).value("fileDir")

            hasil = self.sqlDb.selectQuery(querySQL="SELECT fileDir FROM fileJobTable")
            allFileDir = {file[0] for file in hasil if os.path.isfile(file[0])}
            if currentFileDir not in allFileDir and os.path.isfile(currentFileDir):
                self.sqlDb.executeQuery(
                    querySQL="INSERT INTO fileJobTable(fileName, fileDir, fileExt) SELECT fileName, fileDir, fileExt FROM photoCancelledTable WHERE fileDir = ?",
                    params=[currentFileDir]
                )
                MM_.showMsg(self, "Informasi: File Direstorasi",
                            f"File {os.path.basename(currentFileDir)} telah dipindahkan menuju tabel 'Foto Baru'!",
                            QMessageBox.Icon.Information, QMessageBox.StandardButton.Ok)

            else:
                MM_.showMsg(self, "Informasi: File Gagal Direstorasi",
                            f"File {os.path.basename(currentFileDir)} sudah ada pada tabel 'Foto Baru' atau file tersebut sudah dihapus. Lakukan verifikasi mandiri!",
                            QMessageBox.Icon.Warning, QMessageBox.StandardButton.Ok)
                
            self.sqlDb.executeQuery(querySQL="DELETE FROM photoCancelledTable WHERE fileDir = ?", params=[currentFileDir])
            self.currentRowClicked = None
            self.universalTableView.clearSelection()
            self.universalTableView.clearFocus()
            self.sqlTableModel.select()

    #####================================== FUNGSI TOMBOL MULAI VERIFIKASI FILE ==================================#####
    def startVerifyFile(self):
        """Mulai proses verifikasi file secara asinkron"""
        if self.heavyThreadLoaderStatus == 0:
            self.sqlDb.executeQuery(
                querySQL="INSERT INTO verifyFileTable(fileName, fileDir, fileExt) SELECT fileName, fileDir, fileExt FROM fileJobTable"
            )
            self.sqlDb.executeQuery(
                querySQL="DELETE FROM fileJobTable"
            )
            hasil = self.sqlDb.selectQuery(
                querySQL="SELECT fileDir FROM verifyFileTable WHERE fileFormat = '-'"
            )
            allFileToProcess = [file[0] for file in hasil
                                if os.path.isfile(file[0])]
            if len(allFileToProcess) > 0:
                self.changePage("Siap Diproses", 1)
                self.registerAsync(1)

                self.verifyFileCount = len(allFileToProcess)
                for file in allFileToProcess:
                    self.pool.apply_async(backend.verifyImageFile,
                                        args=(file,), callback=self.verifyFileIPC.put)
                self.runningProgressBar.setRange(0, self.verifyFileCount)
                self.RunningProgressCaption.setText("Proses Verifikasi Sedang Dimulai")

            else:
                MM_.showMsg(self, "Oops.. Ada yang Tidak Beres",
                            "Tidak ada file baru yang harus diverifikasi!")
        
        else:
            MM_.showMsg(self, "Oops.. Tidak Diizinkan",
                        "Proses berat sedang berjalan di dalam aplikasi. Proses baru akan dapat dimulai setelah proses berat terakhir selesai.",
                        QMessageBox.Icon.Warning)

    def checkQueueVerifyFile(self):
        """Sebuah fungsi untuk mengecek IPC dari hasil Asinkronuous verifyFile"""
        while not self.verifyFileIPC.empty():
            hasil = self.verifyFileIPC.get()
            self._bufferVerifikasiFile.append(hasil)
            if len(self._bufferVerifikasiFile) >= 5:
                self.sqlDb.executeQuery(
                    querySQL="UPDATE verifyFileTable SET fileExt = ?, fileFormat = ?, isSupported = ?, isNotCorrupted = ?, isNotVirus = ?, fileSize0 = ? WHERE fileName = ?",
                    params=self._bufferVerifikasiFile, isMultipleParams=True
                )
                self._bufferVerifikasiFile.clear()

            self.doneVerifyCount += 1
            self.runningProgressBar.setValue(self.doneVerifyCount)
            self.RunningProgressCaption.setText(f"{self.doneVerifyCount}/{self.verifyFileCount} Foto Telah Diverifikasi")
            
            if self.doneVerifyCount == self.verifyFileCount:
                if len(self._bufferVerifikasiFile) > 0:
                    self.sqlDb.executeQuery(
                    querySQL="UPDATE verifyFileTable SET fileExt = ?, fileFormat = ?, isSupported = ?, isNotCorrupted = ?, isNotVirus = ?, fileSize0 = ? WHERE fileName = ?",
                    params=self._bufferVerifikasiFile, isMultipleParams=True
                    )
                    self._bufferVerifikasiFile.clear()
                self.RunningProgressCaption.setText(f"{self.doneVerifyCount} dari {self.verifyFileCount} Foto Lolos Verifikasi!")
                self.unregisterAsync()
                self.doneVerifyCount = 0
                QTimer.singleShot(1000, lambda: self.forceUpdateTable(True))

    #####========================================== FUNGSI TOMBOL BUKA PENGATURAN KOMPRESI ==========================================#####
    def openCompressSettings(self):
        """Buka pengaturan kompresi"""
        window = WM_.openWindow(PengaturanKompresi, self.userPersonalization)

    #####========================================== FUNGSI TOMBOL KOMPRESI FILE ===========================================#####
    def startCompression(self):
        """Fungsi untuk menampilkan summary kompresi sebelum sistem memulai"""
        _readyToCompress = self.sqlDb.selectQuery(
            querySQL="SELECT fileDir FROM verifyFileTable WHERE isSupported = 1 AND isNotCorrupted = 1 AND isNotVirus = 1"
        )
        allFileToCompress = [file[0] for file in _readyToCompress if os.path.isfile(file[0])]
        if self.heavyThreadLoaderStatus == 0:
            if len(allFileToCompress) > 0:
                _compressconfirm = WM_.openWindow(CompressConfirmation, self.userPersonalization, self.sqlDb, allFileToCompress)
                _compressconfirm.doneAction.connect(self.compressionJob)
            else:
                MM_.showMsg(self, "Oops.. 0 Job",
                            "Belum ada file yang siap untuk dikompresi. Silahkan cek kembali atau lakukan verifikasi pada file yang belum diverifikasi!")

        else:
            MM_.showMsg(self, "Oops.. Tidak Diizinkan",
                        "Proses berat sedang berjalan di dalam aplikasi. Proses baru akan dapat dimulai setelah proses berat terakhir selesai.",
                        QMessageBox.Icon.Warning)


    def compressionJob(self):
        """Mulai kompresi file"""
        hariIni = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        allQueryNonParams = (
"""INSERT INTO compressedFileTable(fileName, fileDir, fileExt, fileFormat, isSupported, isNotCorrupted, isNotVirus, fileSize0)
SELECT fileName, fileDir, fileExt, fileFormat, isSupported, isNotCorrupted, isNotVirus, fileSize0 FROM verifyFileTable
WHERE isSupported = 1 AND isNotCorrupted = 1 AND isNotVirus = 1""",
"""INSERT INTO photoRejectedTable(fileName, fileDir, fileExt, fileFormat, isSupported, isNotCorrupted, isNotVirus)
SELECT fileName, fileDir, fileExt, fileFormat, isSupported, isNotCorrupted, isNotVirus FROM verifyFileTable
WHERE isSupported != 1 OR isNotCorrupted != 1 OR isNotVirus != 1""",
"""DELETE FROM verifyFileTable"""
        )
        for q in allQueryNonParams:
            self.sqlDb.executeQuery(q)
        self.sqlDb.executeQuery(querySQL="UPDATE photoRejectedTable SET dateRejected = ?",
                                params=(hariIni,))
        hasil = self.sqlDb.selectQuery(querySQL="SELECT fileDir FROM compressedFileTable")
        allFileToCompress = [file[0] for file in hasil
                                if os.path.isfile(file[0])]
        self.compressionFileCount = len(allFileToCompress)
        
        if self.compressionFileCount > 0:
            self.compressionFileCount = len(allFileToCompress)
            defaultSaveDir = os.path.join(os.environ["USERPROFILE"], "Downloads")

            mpSettings = 1_000_000*self.userPersonalization.getUserConfig('compressSettings',0)
            photoQualitySettings = self.userPersonalization.getUserConfig('compressSettings',1)
            saveLocation = self.userPersonalization.getUserConfig('compressSettings',2)
            saveFormat = self.userPersonalization.getUserConfig('compressSettings',3)
            deleteOriFile = self.userPersonalization.getUserConfig('compressSettings', 4)
            resamplingAlgorithm = self.userPersonalization.getUserConfig('compressSettings', 5)

            if saveLocation == defaultSaveDir:
                saveLocation = os.path.join(defaultSaveDir, f"Compressed-{datetime.now().strftime("%d%m%Y-%H%M%S")}")
                os.makedirs(saveLocation, exist_ok=True)
            
            self.changePage("Selesai Diproses", 2)
            self.registerAsync(2)
            self.runningProgressBar.setRange(0, self.compressionFileCount)
            self.RunningProgressCaption.setText("Proses Kompresi Sedang Dimulai")

            for file in allFileToCompress:
                self.pool.apply_async(compressModule.compressImage,
                                        args=(file, saveLocation, resamplingAlgorithm,
                                        mpSettings, photoQualitySettings, saveFormat,
                                        bool(deleteOriFile)), callback=self.compressFileIPC.put)

        else:
            MM_.showMsg(self, "Oops.. Kami Menemukan Sesuatu",
                        "Tidak ada file yang siap untuk dikompresi. Silahkan cek kembali ya!")

    def checkQueueStartCompression(self):
        """Fungsi untuk mengecek IPC dari hasil async startCompression"""
        while not self.compressFileIPC.empty():
            hasil = self.compressFileIPC.get()
            self._bufferCompressFile.append(hasil)
            if len(self._bufferCompressFile) >= 5:
                self.sqlDb.executeQuery(
                    querySQL="update compressedFileTable SET compressStatus = ?, fileSize1 = ?, sizeReduced = ?, savePath = ?, isDeleted = ? WHERE fileName = ?", 
                    params=self._bufferCompressFile, isMultipleParams=True
                )
                self._bufferCompressFile.clear()

            self.doneCompressionCount += 1
            self.runningProgressBar.setValue(self.doneCompressionCount)
            self.RunningProgressCaption.setText(f"{self.doneCompressionCount}/{self.compressionFileCount} Foto Telah Dikompresi")

            if self.doneCompressionCount == self.compressionFileCount:
                if len(self._bufferCompressFile) > 0:
                    self.sqlDb.executeQuery(
                        querySQL="update compressedFileTable SET compressStatus = ?, fileSize1 = ?, sizeReduced = ?, savePath = ?, isDeleted = ? WHERE fileName = ?", 
                        params=self._bufferCompressFile, isMultipleParams=True
                    )
                    self._bufferCompressFile.clear()
                totalPenghematan = self.sqlDb.selectQuery(
                    querySQL="SELECT SUM(sizeReduced) FROM compressedFileTable WHERE compressStatus = 1"
                )
                self.RunningProgressCaption.setText(f"Proses Selesai! Anda Menghemat {humanReadableSize(totalPenghematan[0][0])}")
                self.unregisterAsync()
                self.doneCompressionCount = 0
                QTimer.singleShot(1000, lambda: self.forceUpdateTable(True))
    
    #####===================================== FUNGSI TOMBOL TUNJUKKAN FILE ====================================#####
    def revealFileOnFE(self):
        """Saat pengguna menekan row dan memencet reveal file 
        'JADI GWEJ LUPA FILE APA SIH YANG GWEH MASUKIN?'"""
        if self.currentRowClicked != None:
            currentRowRecord = self.sqlTableModel.record(self.currentRowClicked)
            fileDir = currentRowRecord.value("fileDir")
            if not os.path.isfile(fileDir):
                MM_.showMsg(self, "Terjadi Kesalahan",
                            f"Ooops! file yang kamu pilih:[{fileDir}] tidak ada eksistensinya. Kami membantu Anda menyelesaikannya dengan menghapusnya dari list.",
                            QMessageBox.Icon.Critical)
                self.sqlTableModel.removeRow(self.currentRowClicked)
                self.sqlTableModel.submitAll()

            else:
                if sys.platform == "win32":
                    subprocess.run(["explorer", "/select,", f"{fileDir}"])

                else:
                    try:
                        subprocess.run(["xdg-open", os.path.dirname(fileDir)])

                    except Exception:
                        MM_.showMsg(self, "Oops.. Masalah Kompatibilitas",
                                    f"100% BUKAN kesalahan Anda... Tetapi sepertinya platform Anda/API belum mendukung hal ini. Catat detail ini dan hubungi pengembang:\nCommand: 'xdg-open' status FAILED\nOS: 'Unknown' defined as '{sys.platform}'",
                                    QMessageBox.Icon.Critical)
            self.currentRowClicked = None
            self.universalTableView.clearSelection()
            self.universalTableView.clearFocus()

    #####============================= FUNGSI REFRESH TABLE ==========================#####
    def forceUpdateTable(self, isManuallyCalled:bool=False):
        """Paksa update SQLTable apapun yang sedang online"""
        if isManuallyCalled == True:
            hasil = self.sqlTableModel.select()
            if hasil == True:
                self.reloadTable.setText("Refresh Tabel\nSukses")
            else:
                self.reloadTable.setText("Refresh Tabel\nGagal")
            QTimer.singleShot(1000, self.forceUpdateTableStatusReset)
        else:
            if self.currentTableModel == self.intensiveLoadTable:
                hasil = self.sqlTableModel.select()
                if hasil == True:
                    self.reloadTable.setText("Refresh Tabel\nSukses")
                else:
                    self.reloadTable.setText("Refresh Tabel\nGagal")
                QTimer.singleShot(1000, self.forceUpdateTableStatusReset)

    def forceUpdateTableStatusReset(self):
        """reset status reload tabel jadi nama tombol itu lagi"""
        self.reloadTable.setText("Refresh\nTabel")

    #####==================Fungsi untuk Progressbar Proses Berat (ASYNC) ================######
    def registerAsync(self, tableModel:Literal[1,2]):
        """Fungsi yang ditrigger setelah sebuah heavy thread loader async berjalan"""
        self.pool = Pool(processes=self.numWorkers)
        self.heavyThreadLoaderStatus = 1
        self.intensiveLoadTable = tableModel
        for key, listQTimer in self.allAsyncTimer.items():
            if key == tableModel:
                for i, timer in enumerate(listQTimer):
                    timer.start(self.allTimerTick[i])

        for qObject in self.allProgressWidget:
            qObject.setVisible(True)

    def unregisterAsync(self):
        """Fungsi yang ditrigger sesaat sebuah async berhenti/selesai"""
        self.pool.close()
        for key, listQTimer in self.allAsyncTimer.items():
            if key == self.intensiveLoadTable:
                for timer in listQTimer:
                    timer.stop()
        self.intensiveLoadTable = False

        QTimer.singleShot(2000, self.clearProgressBar)
    
    def clearProgressBar(self):
        """Fungsi untuk menghilangkan progressbar setelah beberapa saat ditampilkan (setelah proses berat)"""
        self.heavyThreadLoaderStatus = 0
        for qObject in self.allProgressWidget:
            qObject.setVisible(False)
        self.runningProgressBar.setValue(0)
        self.RunningProgressCaption.setText("")

    ##### DELEGATE TABLE INIT (FOR GUI) ######
    ##### PUT AT THE BOTTOM BECAUSE OF IT'S CRITICAL WASN'T VERY MATTER #####
    #####---------------------------------------------------------------#####
    ##### PAGE 1: fileJobTable #####
    def fileJobTableDelegateInit(self):
        """Table Delegate Init untuk halaman 'Foto Baru'"""
        delegateTableLeftAlign = TableAlignDelegate(Qt.AlignmentFlag.AlignLeft, self.universalTableView)
        delegateTableCenterAlign = TableAlignDelegate(Qt.AlignmentFlag.AlignCenter, self.universalTableView)
        for i in range(0, 2):
            self.universalTableView.setItemDelegateForColumn(i, delegateTableCenterAlign)
        self.universalTableView.setItemDelegateForColumn(2, delegateTableLeftAlign)
        self.universalTableView.setItemDelegateForColumn(3, delegateTableCenterAlign)

    ##### PAGE 2: verifyFileTable #####
    def verifyFileTableDelegateInit(self):
        """Table Delegate Init untuk tabel 'Siap Diproses'"""
        for i in range(0,2):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateTableCenterAlign)
        self.universalTableView.setItemDelegateForColumn(2, self.delegateTableLeftAlign)
        for i in range(3,5):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateTableCenterAlign)
        for i in range(5,8):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateTableInterpret)
        self.universalTableView.setItemDelegateForColumn(8, self.delegateFileSize)

    ##### PAGE 3: compressedFileTable #####
    def compressedFileTableDelegateInit(self):
        """Table Delegate Init untuk tabel 'Selesai Diproses'"""
        for i in range(0, 2):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateTableCenterAlign)
        self.universalTableView.setItemDelegateForColumn(2, self.delegateTableLeftAlign)
        for i in range(3,5):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateTableCenterAlign)
        for i in range(5,8):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateTableInterpret)
        for i in range(8,11):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateFileSize) 
        self.universalTableView.setItemDelegateForColumn(11, self.delegateTableInterpret) 
        self.universalTableView.setItemDelegateForColumn(12, self.delegateTableCenterAlign)
        self.universalTableView.setItemDelegateForColumn(13, self.delegateTableInterpret) 

    ##### PAGE 4: photoRejectedTable #####
    def photoRejectedTableDelegateInit(self):
        """Table Delegate Init untuk tabel 'Foto Ditolak'"""
        for i in range(0,2):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateTableCenterAlign)
        self.universalTableView.setItemDelegateForColumn(2, self.delegateTableLeftAlign)
        for i in range(3,5):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateTableCenterAlign)
        for i in range(5,8):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateTableInterpret)
        self.universalTableView.setItemDelegateForColumn(8, self.delegateFileSize)
        self.universalTableView.setItemDelegateForColumn(9, self.delegateTableCenterAlign)

    ##### PAGE 5: photoCancelledTable #####
    def photoCancelledTableDelegateInit(self):
        """Table Delegate Init untuk tabel 'Batal Diproses'"""
        for i in range(0,2):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateTableCenterAlign)
        self.universalTableView.setItemDelegateForColumn(2, self.delegateTableLeftAlign)
        for i in range(3,5):
            self.universalTableView.setItemDelegateForColumn(i, self.delegateTableCenterAlign)

    def closeWindow(self, forceClose=False):
        """Konfirmasi pertanyaan sebelum menutup jendela"""
        minimizeTray = self.userPersonalization.getUserConfig('minimizeTray',0) if forceClose == False else 0
        if minimizeTray == 1:
            try:
                self.ecoQOS.setPowerMode(0)
            except Exception as e:
                MM_.showMsg(self, "Terjadi Kesalahan - API Windows", f"{e}",
                            QMessageBox.Icon.Warning)
            self.systemTray.show()
            self.hide()

        else:
            if self.heavyThreadLoaderStatus == 0:
                jawaban = MM_.showMsg(self, "Konfirmasi",
                                    "Apakah Anda ingin menutup aplikasi ini?",
                                    QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
                if jawaban == QMessageBox.Yes:
                    WM_.closeWindow(HomeScreen)
                    sys.exit(0)

            else:
                MM_.showMsg(self, "Oops.. Tidak Sekarang!",
                            "Sedang ada proses berat berjalan di dalam aplikasi, entah proses verifikasi foto atau kompresi. Silahkan tunggu hingga proses tersebut selesai!",
                            QMessageBox.Icon.Warning)

    def closeEvent(self, event):
        """Mencegah penutupan tidak sengaja melalui tombol x saat aplikasi berjalan"""
        event.ignore()
        self.closeWindow()

#### <!---------------------- MENU BAR WINDOW ---------------------------!> ####
#### Window yang bisa diakses lewat menu bar ####
class CPUSettings(QMainWindow, PerfSettingCPU.Ui_MainWindow):
    doneAction = Signal()
    def __init__(self, uPInstancePassThrought:backend.UserPersonalization):
        super().__init__()
        self.setupUi(self)

        #### CONST for Window
        self.appIcon = ':/ai_appDefaultIcon'
        self.userPersonalization = uPInstancePassThrought
        self.maxCore = cpu_count()

        #### Init the first run
        self.initGUI()

        #### Signal and Slots
        self.userDefiniedCPU.valueChanged.connect(self.onUserChangeCPU)
        self.simpan.clicked.connect(self.onSettingsSaved)
        self.batal.clicked.connect(self.closeWindow)

    def initGUI(self):
        """Mempersiapkan komponen GUI (Max CPU Settings, dll) agar UI Siap Dipakai"""
        self.setWindowTitle("Pengaturan CPU")
        self.setWindowIcon(QIcon(self.appIcon))

        self.cpuAvailable.setReadOnly(True)
        self.cpuAvailable.setText(f"{self.maxCore} Tersedia")
        self.userDefiniedCPU.setMaximum(self.maxCore)
        self.userDefiniedCPU.setMinimum(1)
        self.userDefiniedCPU.setSingleStep(1)
        self.userDefiniedCPU.setValue(max(1, self.maxCore-2))

    def onUserChangeCPU(self, val):
        """Respons khusus ketika user mengubah jumlah CPU Mutlak yang digunakan di range yang diluar nalar"""
        if val >= self.maxCore:
            MM_.showMsg(self, "Pengaturan Tidak Valid",
                     "Maaf, kami tidak diizinkan untuk memakai seluruh " \
                     "Core CPU perangkat Anda untuk mencegah instabilitas sistem! Perangkat Anda membutuhkan minimal 1 Core untuk tetap berfungsi secara stabil.",
                     QMessageBox.Icon.Warning)
            self.userDefiniedCPU.setValue(max(1, self.maxCore-1))

        elif val <= 2:
            jawaban = MM_.showMsg(self, "Menggunakan CPU Minimum",
                                    f"Anda yakin untuk memakai hanya {val} dari {self.maxCore} jumlah CPU yang tersedia? Performa aplikasi (seperti ketika melakukan verifikasi file/kompresi) mungkin menurun. Jika perangkat Anda memiliki core yang terbatas, maka ini bukan masalah.",
                                    QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if jawaban != QMessageBox.Yes:
                self.userDefiniedCPU.setValue(max(1, val+1))

    def onSettingsSaved(self):
        """Simpan pengaturan yang dibuat oleh pengguna"""
        self.userDefiniedCPU.setReadOnly(True)
        self.userPersonalization.editUserConfig('perfSettings', 0, 1)
        self.userPersonalization.editUserConfig('perfSettings', 1, self.userDefiniedCPU.value())
        self.doneAction.emit()
        self.closeWindow(True)

    def closeWindow(self, withOutQuestioning=False):
        """Tutup jendela, dengan flag withOutQuestioning buat (ignore question)"""
        if withOutQuestioning:
            self.closeWindowAction()

        else:
            jawaban = MM_.showMsg(self, "Konfirmasi Tutup Jendela",
                                    "Anda yakin ingin menutup jendela ini? Segala data yang tidak tersimpan akan hilang.",
                                    QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if jawaban == QMessageBox.Yes:
                self.closeWindowAction()

    def closeWindowAction(self):
        """Fungsi untuk menutup jendela CPUSettings melalui WindowManager"""
        WM_.closeWindow(CPUSettings)

    def closeEvent(self, event):
        """Mencegah penutupan tidak disengaja melalui tombol silang jendela"""
        self.closeWindow()
        event.ignore()

#### <!--------------------------- Dynamic Button Window ------------------------------!>
#### Window buat QToolButton yang kalau tombolnya dihover, tombolnya nyala
class PilihFileAtauFolder(QMainWindow, selectNewFile.Ui_MainWindow):
    """Is accessible from page 0 only"""
    doneAction = Signal()
    def __init__(self, dbPassThrough:backend.QNativeFileDatabase):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("Pilih File atau Folder")

        #### CONST FOR Icon ####
        self.fileAndFolderIcon = {":/nf_newFileFolder": [self.newPhotoFile, self.newFolder], 
                                  ":/nf_deleteSelected": [self.deletePhotoFile, self.deleteFolder], 
                                  ":/nf_resetTable": [self.resetFolderTable, self.resetPhotoTable]}
        self.appIcon = ':/ai_appDefaultIcon'

        #### CONST For File Button Navigation
        self.fileButton = {
            0: [self.newPhotoFile, self.deletePhotoFile, self.resetPhotoTable],
            1: [self.newFolder, self.deleteFolder, self.resetFolderTable]
        }

        #### CONST for FileType ####
        self.validExt = {'.jpg', '.jpeg', '.png', '.webp', 'mpo', '.heic', '.heif'}

        #### CONST FOR QSqlTableModel ####
        self.sqlDb = dbPassThrough
        self.photoTableModel = QSqlTableModel(self, db=self.sqlDb.fileDatabase)
        self.photoTableModel.setTable("newFileTable")
        self.photoTableModel.setEditStrategy(QSqlTableModel.EditStrategy.OnManualSubmit)
        self.photoTableHeader = {"No.": 30, "Nama File": 90, "Lokasi Simpan": 250, "Ekstensi File": 80}
        self.photoTableModel.select()
        self.photoTableView.setModel(self.photoTableModel)

        self.folderTableModel = QSqlTableModel(self, db=self.sqlDb.fileDatabase)
        self.folderTableModel.setTable("newFolderTable")
        self.folderTableModel.setEditStrategy(QSqlTableModel.EditStrategy.OnManualSubmit)
        self.folderTableHeader = {"No.":30, "Nama Folder": 90, "Lokasi Simpan": 250}
        self.folderTableModel.select()
        self.folderTableView.setModel(self.folderTableModel)

        #### CONST for Table View ####
        self.allTableView = {
            self.photoTableView: self.photoTableModel,
            self.folderTableView: self.folderTableModel
        }
        self.photoTableCurrentRowClicked = None
        self.folderTableCurrentRowClicked = None

        #### CONST for Simpan dan Tutup Animation ####
        self.saveCloseTimerAnimation = QTimer(self)
        self.countPoint = 1

        #### CONST untuk secondary thread buat fetch file
        self.pConn, self.cConn = Pipe()
        self.fetchFileMP = None
        self.fetchFileMPTimer = QTimer(self)

        #### Drag And Drop Filter ####
        self.photoTableDropFilter = TableViewDragnDropFilter(self.photoTableView, self.photoTableModel, self.sqlDb, 'File', self)
        self.photoTableView.installEventFilter(self.photoTableDropFilter)
        self.folderTableDropFilter = TableViewDragnDropFilter(self.folderTableView, self.folderTableModel, self.sqlDb, 'Folder', self)
        self.folderTableView.installEventFilter(self.folderTableDropFilter)

        #### Init Window ####
        self.initIcon()
        self.initButton()
        self.initTableView()

        #### SIGNAL & SLOTS FOR PHOTO OPTION ####
        self.photoTableView.clicked.connect(self.photoTableRowClicked)
        self.fileOption.clicked.connect(self.fileOptionTriggered)
        self.newPhotoFile.clicked.connect(self.chooseFileFoto)
        self.deletePhotoFile.clicked.connect(self.deletePhoto)
        self.resetPhotoTable.clicked.connect(self.functResetPhotoTabel)

        #### SIGNAL & SLOTS FOR FOLDER OPTION ####
        self.folderTableView.clicked.connect(self.folderTableRowClicked)
        self.folderOption.clicked.connect(self.folderOptionTriggered)
        self.newFolder.clicked.connect(self.chooseFolder)
        self.deleteFolder.clicked.connect(self.functDeleteFolder)
        self.resetFolderTable.clicked.connect(self.functResetFolderTable)

        #### SIGNAL & SLOTS FOR SECONDARY THREAD, ANIMATION, CLOSE AND SAVE BUTTON ####
        self.fetchFileMPTimer.timeout.connect(self.processFileQueue)
        self.saveCloseTimerAnimation.timeout.connect(self.simpanDanTutupAnim)
        self.simpanDanTutup.clicked.connect(self.functSimpanDanTutup)
        self.batal.clicked.connect(self.tutupJendela)

    def initTableView(self):
        """Persiapkan table view dengan menyetel beberapa hal dan memastikan tabel dalam posisi off"""
        delegateTableCenterAlign = TableAlignDelegate(Qt.AlignmentFlag.AlignCenter, self)
        delegateTableLeftAlign = TableAlignDelegate(Qt.AlignmentFlag.AlignLeft, self)
        for i in range(0,2):
            self.folderTableView.setItemDelegateForColumn(i, delegateTableCenterAlign)
            self.photoTableView.setItemDelegateForColumn(i, delegateTableCenterAlign)
        self.photoTableView.setItemDelegateForColumn(3, delegateTableCenterAlign)

        for tableView, tableModel in self.allTableView.items():
            for i, (colHead, colWidth) in enumerate(self.photoTableHeader.items() 
                                                    if tableView==self.photoTableView 
                                                    else self.folderTableHeader.items()):
                tableModel.setHeaderData(i, Qt.Orientation.Horizontal, colHead)
                tableView.setColumnWidth(i, colWidth)
                tableView.setItemDelegateForColumn(2, delegateTableLeftAlign)
                tableView.verticalHeader().setVisible(False)
                tableView.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
                tableView.setAcceptDrops(True)
                tableView.setDisabled(True)

    def initButton(self):
        """Pastikan semua tombol untuk tabel dalam keadaan mati"""
        for _, toolButtons in self.fileButton.items():
            for toolButton in toolButtons:
                toolButton.setDisabled(True)
        
    def initIcon(self):
        """Initialize the button icon"""
        self.setWindowIcon(QIcon(self.appIcon))
        for file, buttons in self.fileAndFolderIcon.items():
            for button in buttons:
                button.setIcon(QIcon(file))
    
    def fileOptionTriggered(self):
        """Menyalakan tombol spesifik mode foto"""
        if self.fileOption.checkState() == Qt.CheckState.Checked:
            self.fileOption.setCheckState(Qt.CheckState.Checked)
            self.photoTableView.setEnabled(True)

            for identifier, toolButtons in self.fileButton.items():
                if identifier == 0:
                    for button in toolButtons:
                        button.setEnabled(True)
        else:
            self.fileOption.setCheckState(Qt.CheckState.Unchecked)
            self.photoTableView.setEnabled(False)
            for identifier, toolButtons in self.fileButton.items():
                if identifier == 0:
                    for button in toolButtons:
                        button.setEnabled(False)

    def chooseFileFoto(self):
        """Respons ketika pengguna menekan tombol newPhotoFile"""
        hasil1 = self.sqlDb.selectQuery(querySQL="SELECT fileDir FROM newFileTable")
        hasil2 = self.sqlDb.selectQuery(querySQL="SELECT fileDir FROM fileJobTable")

        existingFiles = {file[0] for file in hasil1} | {file[0] for file in hasil2}
        userChoosedFile = chooseFiles(self, judul="Pilih File Foto")

        if userChoosedFile:
            dataToInsert = []
            for file in userChoosedFile:
                fileExt = os.path.splitext(file)[1].lower()
                if fileExt not in self.validExt:
                    continue
                fileNormPath = os.path.normpath(file)
                if fileNormPath in existingFiles:
                    continue
                if not os.path.isfile(file):
                    continue
                dataToInsert.append((os.path.basename(file), fileNormPath, fileExt))
                existingFiles.add(fileNormPath)

            if dataToInsert:
                self.sqlDb.executeQuery(
                    querySQL="INSERT INTO newFileTable(fileName, fileDir, fileExt) VALUES (?,?,?)",
                    params=dataToInsert, isMultipleParams=True
                )
                self.photoTableModel.select()

    def photoTableRowClicked(self, index):
        """Respons ketika pengguna menekan pada isian tabel foto"""
        self.photoTableCurrentRowClicked = index.row()

    def deletePhoto(self):
        """Respons saat pengguna menekan isian tabel foto, dan menekan hapus"""
        if self.photoTableCurrentRowClicked != None:
            jawaban = MM_.showMsg(self, "Konfirmasi", "Anda yakin untuk menghapus kolom terpilih?",
                                    QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if jawaban == QMessageBox.Yes:
                self.photoTableModel.removeRow(self.photoTableCurrentRowClicked)
                self.photoTableModel.submitAll()
            
            self.photoTableCurrentRowClicked = None
            self.photoTableView.clearSelection()
            self.photoTableView.clearFocus()

        else:
            MM_.showMsg(self, "Uhm... Sepertinya Ada Yang Terlewat", "Anda belum memilih baris apapun!")

    def functResetPhotoTabel(self):
        """Respons saat pengguna menekan tombol reset gambar tabel (danger zone)"""
        if self.photoTableModel.rowCount() > 0:
            jawaban = MM_.showMsg(self, "AREA BERBAHAYA", "Anda yakin untuk menghapus seluruh kolom terisi?",
                                    QMessageBox.Icon.Warning, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if jawaban == QMessageBox.Yes:
                self.sqlDb.executeQuery(
                    querySQL="DELETE FROM newFileTable"
                )
                self.photoTableModel.select()
    
    def folderOptionTriggered(self):
        """Menyalakan tombol spesifik mode file"""
        if self.folderOption.checkState() == Qt.CheckState.Checked:
            self.folderOption.setCheckState(Qt.CheckState.Checked)
            self.folderTableView.setEnabled(True)

            for identifier, toolButtons in self.fileButton.items():
                if identifier == 1:
                    for button in toolButtons:
                        button.setEnabled(True)

        else:
            self.folderOption.setCheckState(Qt.CheckState.Unchecked)
            self.folderTableView.setEnabled(False)
            for identifier, toolButtons in self.fileButton.items():
                if identifier == 1:
                    for button in toolButtons:
                        button.setEnabled(False)

    def chooseFolder(self):
        """Respons ketika pengguna menekan tombol newFolder"""
        hasil = self.sqlDb.selectQuery(querySQL="SELECT folderPath FROM newFolderTable")
        folderSudahAda = {folder[0] for folder in hasil}
        userChoosedFolder = chooseFolder(self, judul="Pilih Folder Foto")

        if userChoosedFolder:
            userChoosedFolderNormPath = os.path.normpath(userChoosedFolder)
            if userChoosedFolderNormPath not in folderSudahAda and os.path.isdir(userChoosedFolderNormPath):
                self.sqlDb.executeQuery(
                    querySQL="INSERT INTO newFolderTable(folderName, folderPath) VALUES (?,?)",
                    params=[os.path.basename(userChoosedFolderNormPath),userChoosedFolderNormPath]
                )
            self.folderTableModel.select()
    
    def folderTableRowClicked(self, index):
        """Respons ketika pengguna menekan pada isian tabel foto"""
        self.folderTableCurrentRowClicked = index.row()

    def functDeleteFolder(self):
        """Respons saat pengguna menekan tombol hapus folder (folderTableCurrentRow is Exists)"""
        if self.folderTableCurrentRowClicked != None:
            jawaban = MM_.showMsg(self, "Konfirmasi", "Anda yakin untuk menghapus kolom terpilih?",
                                    QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if jawaban == QMessageBox.Yes:
                self.folderTableModel.removeRow(self.folderTableCurrentRowClicked)
                self.folderTableModel.submitAll()

            self.folderTableCurrentRowClicked = None
            self.folderTableView.clearSelection()
            self.folderTableView.clearFocus()

        else:
            MM_.showMsg(self, "Uhm... Sepertinya Ada Yang Terlewat", "Anda belum memilih baris apapun!")

    def functResetFolderTable(self):
        """Respons saat pengguna menekan tombol reset folder tabel"""
        if self.folderTableModel.rowCount() > 0:
            jawaban = MM_.showMsg(self, "AREA BERBAHAYA", "Anda yakin untuk menghapus seluruh kolom terisi?",
                                    QMessageBox.Icon.Warning, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if jawaban == QMessageBox.Yes:
                self.sqlDb.executeQuery(
                    querySQL="DELETE FROM newFolderTable"
                )
                self.folderTableModel.select()

    def functSimpanDanTutup(self):
        """Menangani permintaan penyimpanan data pengguna"""
        for _, toolButtons in self.fileButton.items():
            for toolButton in toolButtons:
                toolButton.setDisabled(True)

        self.folderOption.setDisabled(True)
        self.fileOption.setDisabled(True)
        self.batal.setDisabled(True)
        self.simpanDanTutup.setDisabled(True)

        if self.folderTableModel.rowCount() > 0:
            self.saveCloseTimerAnimation.start(250)
            hasil = self.sqlDb.selectQuery(
                querySQL="SELECT folderPath FROM newFolderTable"
            )
            allNeedToProcess = backend.filterRedundantPath([file[0] for (file) in hasil])
            self.fetchFileMP = Process(
                target=backend.returnAllFileFromPath,
                args=(allNeedToProcess, self.cConn)
            )
            self.fetchFileMP.start()
            self.fetchFileMPTimer.start(100)

        elif self.photoTableModel.rowCount() > 0:
            self.closeWindowEmitSignal()

        else:
            MM_.showMsg(self, "Tidak Ada Data Baru!", "Anda tidak memasukkan data baru apapun!")
            WM_.closeWindow(PilihFileAtauFolder)

    def processFileQueue(self):
        """Proses Queue yang datang dari subprocess independen"""
        if self.pConn.poll():
            allFiles = self.pConn.recv() 
            self.fetchFileMPTimer.stop()

            if self.fetchFileMP.is_alive():
                self.fetchFileMP.kill()

            if len(allFiles) > 0:
                hasil1 = self.sqlDb.selectQuery(querySQL="SELECT fileDir FROM newFileTable")
                hasil2 = self.sqlDb.selectQuery(querySQL="SELECT fileDir FROM fileJobTable")
                existingFiles = {file[0] for file in hasil1} | {file[0] for file in hasil2}
                dataToInsert = []

                for file in allFiles:
                    fileExt = os.path.splitext(file)[1].lower()
                    if fileExt not in self.validExt:
                        continue
                    fileNormPath = os.path.normpath(file)
                    if fileNormPath in existingFiles:
                        continue
                    if not os.path.isfile(file):
                        continue
                    dataToInsert.append((os.path.basename(file), fileNormPath, fileExt))
                    existingFiles.add(fileNormPath)
                
                if dataToInsert:
                    self.sqlDb.executeQuery(
                        querySQL="INSERT INTO newFileTable(fileName, fileDir, fileExt) VALUES (?,?,?)",
                        params=dataToInsert, isMultipleParams=True
                    )
            self.closeWindowEmitSignal()

    def closeWindowEmitSignal(self):
        """Tutup jendela ini dan diawali dengan mengemit sinyal kepada mainthread"""
        self.saveCloseTimerAnimation.stop()
        self.doneAction.emit()
        WM_.closeWindow(PilihFileAtauFolder)

    def simpanDanTutupAnim(self):
        """Animasi tombol '...' '..' '.' cepat"""
        self.simpanDanTutup.setText("Memuat" + "."*self.countPoint)
        if self.countPoint <= 3:
            self.countPoint += 1
        else:
            self.countPoint = 1

    def tutupJendela(self):
        """Fungsi resmi WindowManager Instance untuk menutup jendela"""
        jawaban = MM_.showMsg(self, "Konfirmasi Untuk Keluar", "Apakah Anda yakin untuk keluar dari jendela ini? Segala data yang tidak tersimpan akan hilang!",
                                QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if jawaban == QMessageBox.Yes:
            self.sqlDb.executeQuery(
                querySQL="DELETE FROM newFolderTable"
            )
            self.sqlDb.executeQuery(
                querySQL="DELETE FROM newFileTable"
            )
            WM_.closeWindow(PilihFileAtauFolder)

    def closeEvent(self, event):
        """Cegah penutupan aplikasi tanpa WindowManager Instance"""
        event.ignore()
        self.tutupJendela()

class PengaturanKompresi(QMainWindow, CompressSettings.Ui_MainWindow):
    """Kelas Window untuk Pengaturan kompresi, akses melalui tombol yang bisa dihover"""
    def __init__(self, UPPassThrough:backend.UserPersonalization):
        super().__init__()
        self.setupUi(self)

        #### Window Const
        self.appIcon = ':/ai_appDefaultIcon'
        self.chooseDirIcon = ':/cs_chooseFolderIcon'
        self.recommendedSettingsIcon = ':/cs_recommenddedSettingsIcon'
        self.openSamplePhotoIcon = ':/cs_openSamplePhotoIcon'

        self.userPersonalization = UPPassThrough
        self.defaultSavePath = os.path.join(os.environ["USERPROFILE"], "Downloads")
        self.allSettings = [self.megaPixel, self.photoQuality, self.chooseDir, self.recommendedSettings, 
                            self.deleteOriginalFile, self.saveFormat, self.resamplingAlgorithm]
        self.lineEditFilter = LineEditDragnDropFolder(self.saveLocation, self)

        self.allResamplingTip = {
            0: "Metode paling dasar dan cepat. Hasil gambar sangat tajam secara kasar dan memunculkan efek kotak-kotak (pixelated). Sangat ideal untuk pixel art, elemen UI, atau kebutuhan komputasi instan.",
            1: "Algoritma standar industri. Mempertahankan detail mikroskopis dengan ketajaman yang sangat tinggi. Menjadi pilihan utama untuk memperbesar (upscaling), tetapi memiliki kelemahan berupa ringing (garis halo).",
            2: "Metode yang meratakan warna sehingga menghasilkan batas bergerigi dengan efek samping sedikit kabur (soft/blur). Hasilnya sedikit lebih baik dari algoritma Nearest.",
            3: "Standar umum fotografi. Gambar dihasilkan dengan warna yang lebih halus dan mendetail dibanding Bilinear. Pilihan tengah yang sangat baik (lebih lambat dari Bilinear, tetapi lebih cepat dari Lanczos).",
            4: "Algoritma untuk mengecilkan gambar (downscaling). Jika digunakan untuk memperbesar gambar (upscaling), hasilnya akan terlihat pecah seperti algoritma Nearest",
            5: "Algoritma unggulan untuk mengecilkan gambar karena kemampuannya untuk mempertahankan ketajaman garis, namun tetap beroperasi dengan kecepatan yang nyaris sama cepatnya dengan Bilinear.",
            6: "Pesaing berat Lanczos untuk membasmi artefak ringing meskipun menghasilkan beban komputasi yang lebih berat. Menghasilkan gambar yang sangat tajam dan natural secara visual dengan performa multithreading CPU yang sangat efisien.",
            7: "Algoritma terbaik dengan beban komputasi yang paling berat, tetapi dapat mematikan seluruh artefak ringing tanpa menipu mata dengan kontras buatan. Ideal untuk citra saintifik, medis, atau arsip penting."
        }
        self.allSaveFormat = (
            "JPEG", "JPEG2000", "PNG",
            "HEIF", "HEIC", "WEBP", "BMP",
            "TIFF", "ICO", "AVIF"
        )

        #### Init Code
        self.initGUI()
        self.initUPSettings()
        self.onResamplingChanged()

        #### Signal & Slots
        self.chooseDir.clicked.connect(self.chooseSaveFolder)
        self.deleteOriginalFile.clicked.connect(self.onDeleteFileCheck)
        self.resamplingAlgorithm.currentIndexChanged.connect(self.onResamplingChanged)
        self.openSamplePhoto.clicked.connect(self.samplePhoto)
        self.recommendedSettings.clicked.connect(self.useRecommendedSettings)
        self.simpanDanTutup.clicked.connect(self.commitAllSettings)
        self.batal.clicked.connect(lambda: self.closeWindow())
    
    def initGUI(self):
        """Persiapkan GUI"""
        self.setWindowIcon(QIcon(self.appIcon))
        self.setWindowTitle("Pengaturan Kompresi")

        self.chooseDir.setIcon(QIcon(self.chooseDirIcon))
        self.recommendedSettings.setIcon(QIcon(self.recommendedSettingsIcon))
        self.openSamplePhoto.setIcon(QIcon(self.openSamplePhotoIcon))

        self.saveLocation.setReadOnly(True)
        self.saveLocation.installEventFilter(self.lineEditFilter)
    
    def initUPSettings(self):
        """Persiapkan pengaturan pengguna yang sebelumnya (kalau ada)"""
        self.megaPixel.setValue(self.userPersonalization.getUserConfig('compressSettings',0))
        self.photoQuality.setValue(self.userPersonalization.getUserConfig('compressSettings',1))

        if self.userPersonalization.getUserConfig('compressSettings',2) == "default" or self.defaultSavePath:
            self.saveLocation.setText(self.defaultSavePath)
            self.defaultFolderToolTip()

        else:
            self.saveLocation.setText(self.userPersonalization.getUserConfig('compressSettings',2))
            self.saveLocation.setToolTip("")

        self.saveFormat.setCurrentIndex(self.allSaveFormat.index(self.userPersonalization.getUserConfig('compressSettings', 3)))
        self.deleteOriginalFile.setChecked(bool(self.userPersonalization.getUserConfig('compressSettings',4)))
        self.resamplingAlgorithm.setCurrentIndex(self.userPersonalization.getUserConfig('compressSettings', 5))
    
    def chooseSaveFolder(self):
        """Fungsi bagi user supaya bisa milih folder untuk simpan file lewat metode klik tombol"""
        choosedFolder = chooseFolder(self, "Pilih Folder Untuk Menyimpan")
        if choosedFolder != None:
            fDirNormPath = os.path.normpath(choosedFolder)
            self.saveLocation.setText(fDirNormPath)
            if fDirNormPath == self.defaultSavePath:
                self.defaultFolderToolTip()
            else:
                self.saveLocation.setToolTip("")

    def defaultFolderToolTip(self):
        self.saveLocation.setToolTip("Folder default di 'Downloads/[Compressed-Tanggal]' untuk menyimpan hasil kompresi.")

    def onDeleteFileCheck(self):
        """Respons ketika pengguna ngecheck delete original file"""
        if self.deleteOriginalFile.isChecked() == True:
            self.deleteOriginalFile.setChecked(False)
            jawaban = MM_.showMsg(self, "AREA BERBAHAYA: KONFIRMASI DIBUTUHKAN",
                                    "Apakah Anda YAKIN UNTUK MENGHAPUS FILE FOTO ASLI setelah dikompresi? Penghapusan ini bersifat irreversible.",
                                    QMessageBox.Icon.Warning, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if jawaban == QMessageBox.Yes:
                self.deleteOriginalFile.setChecked(True)
                MM_.showMsg(self, "Informasi", "File Foto asli AKAN DIHAPUS sesaat setelah proses kompresi selesai")
            else:
                self.deleteOriginalFile.setChecked(False)

        else:
            self.deleteOriginalFile.setChecked(False)
    
    def onResamplingChanged(self):
        """Respons saat pengguna mengubah mode resampling"""
        self.resamplingDesc.setText(
            self.allResamplingTip[self.resamplingAlgorithm.currentIndex()]
        )
    
    def useRecommendedSettings(self):
        """Paling direkomendasikan hehe"""
        _confirm = MM_.showMsg(self, "Pengaturan Akan Ditimpa",
                                 """Anda yakin ingin menimpa pengaturan saat ini dengan pengaturan yang direkomendasikan? Perubahan yang akan terjadi
1. Resolusi akan diubah menjadi 12Mp
2. Kualitas Dipertahankan menjadi 85%,
3. Opsi hapus file foto asli akan diunchecked
4. Format simpan akan diubah menjadi JPEG
Konfirmasi YES bila Anda yakin!""", QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if _confirm == QMessageBox.Yes:
            self.megaPixel.setValue(12)
            self.photoQuality.setValue(85)
            self.deleteOriginalFile.setChecked(False)
            self.saveFormat.setCurrentIndex(self.allSaveFormat.index("JPEG"))

    def samplePhoto(self):
        _wmInstanceOpenWindow = WM_.openWindow(PCompressSampleTest)

    def commitAllSettings(self):
        """Simpan semua pengaturan pengguna"""
        for qObject in self.allSettings:
            qObject.setDisabled(True)
        getSettings = (self.megaPixel.value(), self.photoQuality.value(), self.saveLocation.text(), self.saveFormat.currentText(), int(self.deleteOriginalFile.isChecked()), self.resamplingAlgorithm.currentIndex())
        for i, val in enumerate(getSettings):
            self.userPersonalization.editUserConfig('compressSettings', i, val)
        self.closeWindow(isQuestioned=False)

    def closeWindow(self, isQuestioned:bool=True):
        """Fungsi ramah yang bertanya (atau dioverride) saat jendela mau ditutup"""
        if isQuestioned:
            _konfirmasi = MM_.showMsg(self, "Tutup Jendela", "Apakah Anda yakin ingin menutup jendela ini? Data yang tidak tersimpan akan hilang!",
                                        QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if _konfirmasi == QMessageBox.Yes:
                self._closeWindowFunction()

        elif isQuestioned == False:
            self._closeWindowFunction()

    def _closeWindowFunction(self):
        """Fungsi untuk menutup jendela tanpa ampun"""
        WM_.closeWindow(PengaturanKompresi)

    def closeEvent(self, event):
        """Cegah penutupan jendela tanpa WindowManager Instance"""
        event.ignore()
        self.closeWindow()

class PCompressSampleTest(QMainWindow, pictureSample.Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        #### Window CONST
        self.allScaleButton = {0: [self.beforeScaleUp, self.afterScaleUp],
                               1: [self.beforeScaleDown, self.afterScaleDown]}
        self.allUneditableLineEdit = [self.fileExt, self.fileFormat, self.compressStatus, 
                                      self.fileSize0, self.fileSize1, self.sizeReduced]

        #### Line Edit Below Graphics View
        self.samplePhotoDragDrop = LineEditDragnDropFile(self.samplePhotoDir, self)
        self.samplePhotoDir.setReadOnly(True)
        self.samplePhotoDir.setAcceptDrops(True)
        self.samplePhotoDir.installEventFilter(self.samplePhotoDragDrop)

        #### GRAPHICS VIEW AND SCENE CONST
        self.allImageView = [self.beforeImage, self.afterImage]
        for graphicsView in self.allImageView:
            graphicsView.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
            graphicsView.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)
            graphicsView.setTransformationAnchor(QGraphicsView.ViewportAnchor.AnchorUnderMouse)

        self.beforeImageScale = GraphicsViewScale(self.beforeImage, self)
        self.beforeScene = QGraphicsScene(self)
        self.beforeImage.setScene(self.beforeScene)
        self.beforeCurrentImage = None
        self.beforeImage.installEventFilter(self.beforeImageScale)

        self.afterImageScale = GraphicsViewScale(self.afterImage, self)
        self.afterScene = QGraphicsScene(self)
        self.afterImage.setScene(self.afterScene)
        self.afterCurrentImage = None
        self.afterImage.installEventFilter(self.afterImageScale)

        #### Concurrent Process (async) for pictureSample upload
        self.imgVerifyWorker = None
        self.imgVerifyErrorList = []
        
        #### Timer and MultiProcessing for processRealPicture CONST
        self.pConn, self.cConn = Pipe()
        self.compressSampleMP = None
        self.T_fetchSampleResult = QTimer(self)
        self.sampleResultTempDir = None

        self.currentPos = 0
        self.T_compressStatusAnim = QTimer(self)
        self.allInteractable = [self.choosePhotoFile, self.samplePhotoDir, 
                                 self.megaPixel, self.photoQuality, self.resamplingAlgorithm, self.startCompressSimulation]

        #### Init Code
        self.initGUI()

        #### Signal and Slots
        self.T_fetchSampleResult.timeout.connect(self.checkPipeCompressSample)
        self.T_compressStatusAnim.timeout.connect(self.compressStatusAnim)
        self.choosePhotoFile.clicked.connect(self.chooseSamplePhoto)
        self.beforeScaleUp.clicked.connect(self.beforeImageScale.manualZoomIn)
        self.beforeScaleDown.clicked.connect(self.beforeImageScale.manualZoomOut)
        self.afterScaleUp.clicked.connect(self.afterImageScale.manualZoomIn)
        self.afterScaleDown.clicked.connect(self.afterImageScale.manualZoomOut)
        self.startCompressSimulation.clicked.connect(self.startCompressSample)

    def initGUI(self):
        """Mempersiapkan UI agar siap ditampilkan dan digunakan oleh pengguna"""
        self.setWindowTitle("Sample Kompresi Foto")
        self.setWindowIcon(QIcon(":/ai_appDefaultIcon"))
        self.resamplingAlgorithm.setCurrentIndex(1)

        for key, buttons in self.allScaleButton.items():
            if key == 0:
                for button in buttons: 
                    button.setIcon(QIcon(":/is_scaleUp"))

            elif key == 1:
                for button in buttons:
                    button.setIcon(QIcon(":/is_scaleDown"))
        
        for qButton in self.allUneditableLineEdit:
            qButton.setReadOnly(True)

    def chooseSamplePhoto(self):
        """Memungkinkan pengguna untuk memilih sample foto menggunakan file dialog"""
        foto = chooseFiles(self, "Pilih Sebuah Foto untuk Dijadikan Sampel")
        if foto != None:
            self.samplePhotoDir.setText(foto[0])
            self.processBeforeImage()

    def processBeforeImage(self):
        """Algoritma untuk berkomunikasi dengan QThread untuk memverifikasi file gambar"""
        self.imgVerifyWorker = ImgVerifyWorker(self.samplePhotoDir.text())
        self.imgVerifyWorker.imgSuccess.connect(self.imgVerifyWorker_onSuccess)
        self.imgVerifyWorker.imgError.connect(self.imgVerifyWorker_onError)
        self.imgVerifyWorker.finished.connect(self.imgVerifyWorker_onFinished)
        self.imgVerifyWorker.start()

    def imgVerifyWorker_onSuccess(self, qImage, fileExt, fileFormat, imgSize):
        """Fungsi yang ditrigger imgVerifyWorker saat 
        verifyRealPicture mengalami imgSuccess"""
        pixMapPtr = QPixmap.fromImage(qImage)
        if self.beforeCurrentImage != None:
            self.beforeScene.removeItem(self.beforeCurrentImage)
        self.beforeCurrentImage = self.beforeScene.addPixmap(pixMapPtr)
        self.beforeImage.fitInView(self.beforeImage.sceneRect(), Qt.AspectRatioMode.KeepAspectRatio)

        self.fileSize0.setText(humanReadableSize(imgSize))
        self.fileExt.setText(fileExt)
        self.fileFormat.setText(fileFormat)
        self.compressStatus.setText("Belum Dilakukan!")
        self.fileSize1.setText("-")
        self.sizeReduced.setText("-")
    
    def imgVerifyWorker_onError(self, errMsg):
        """Fungsi yang ditrigger oleh ImgVerifyWorker saat verifyRealPicture
        mengalami imgError"""
        self.imgVerifyErrorList.append(errMsg)

    def imgVerifyWorker_onFinished(self):
        """Fungsi yang ditrigger ImgVerifyWorker saat proses concurrent
        berhasil dan exit (untuk menghapus gambar lama dan set yang baru)"""
        if not len(self.imgVerifyErrorList) <= 0:
            _baseText = "Ups, gambar yang Anda pilih memicu kesalahan sebagai berikut:\n"
            for i, errMsg in enumerate(self.imgVerifyErrorList,1):
                _baseText = _baseText + f"{i}. {errMsg}.\n"
            MM_.showMsg(self, "Kami Ingin Menyampaikan Kabar Buruk", _baseText, QMessageBox.Icon.Critical)
            self.imgVerifyErrorList.clear()

    def startCompressSample(self):
        """Menjalankan rangkaian proses kompresi normal pada secondary thread"""
        beforeImDir = self.samplePhotoDir.text()
        if len(beforeImDir) > 0 and os.path.isfile(beforeImDir):
            self.T_fetchSampleResult.start(500)
            self.T_compressStatusAnim.start(500)
            for qObject in self.allInteractable:
                qObject.setDisabled(True)
            self.sampleResultTempDir = tempfile.TemporaryDirectory(prefix="compressFile_", suffix="temp")
            self.compressSampleMP = Process(
                target=compressModule.compressImageHelper,
                args=(beforeImDir, self.sampleResultTempDir.name, self.resamplingAlgorithm.currentIndex(),
                    self.megaPixel.value()*1000000, self.photoQuality.value(), self.cConn)
            )
            self.compressSampleMP.start()
        
        else:
            MM_.showMsg(self, "Foto Belum Dipilih/Tidak Ada", "Sepertinya Anda belum memilih file foto apapun untuk dijadikan sampel kompresi atau file foto yang Anda pilih tidak tersedia. Silahkan cek kembali!")

    def checkPipeCompressSample(self):
        """Cek apakah foto sudah selesai dikompresi apa belum"""
        if self.pConn.poll():
            compressStatus, fileSize1, sizeSaved, outPath, _, _ = self.pConn.recv()
            self.T_fetchSampleResult.stop()
            self.T_compressStatusAnim.stop()

            if self.compressSampleMP.is_alive():
                self.compressSampleMP.kill()

            if compressStatus == 1:
                if self.afterCurrentImage != None:
                    self.afterScene.removeItem(self.afterCurrentImage)
                self.afterCurrentImage = self.afterScene.addPixmap(QPixmap(outPath))
                self.afterImage.fitInView(self.afterImage.sceneRect(), Qt.AspectRatioMode.KeepAspectRatio)

                self.compressStatus.setText("Kompresi Berhasil")
                self.fileSize1.setText(humanReadableSize(fileSize1))
                self.sizeReduced.setText(humanReadableSize(sizeSaved))

            elif compressStatus == 2:
                self.compressStatus.setText("Kompresi Gagal!")

            else:
                self.compressStatus.setText("Terjadi Kesalahan!")

            self.sampleResultTempDir.cleanup()
            for qObject in self.allInteractable:
                qObject.setDisabled(False)
    
    def postCompressSample(self):
        """Re-enable pengaturan lagi"""
        for qObject in self.allNeedToWatched:
            qObject.setEnabled(True)

    def compressStatusAnim(self):
        """Untuk animasi titik titik loading dinamis saat kompresi berlangsung"""
        self.currentPos += 1
        if self.currentPos > 3:
            self.currentPos = 0
        self.compressStatus.setText("Memproses Kompresi" + "."*self.currentPos)
    
    def closeWindow(self):
        """Fungsi resmi dari WM Instance untuk menutup jendela aplikasi"""
        WM_.closeWindow(PCompressSampleTest)

    def closeEvent(self, event):
        event.ignore()
        jawaban = MM_.showMsg(self, "Udahan Nih Simulasinya?", "Anda yakin ingin keluar dari jendela ini?", 
                                QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if jawaban == QMessageBox.Yes:
            self.closeWindow()

class CompressConfirmation(QMainWindow, compressConfirmation.Ui_MainWindow):
    doneAction = Signal()
    def __init__(self, upPassThrough:backend.UserPersonalization, dbPassThrough:backend.QNativeFileDatabase,
                 allFileToCompress):
        super().__init__()
        self.setupUi(self)

        ##### PASSTHROUGH CONST #####
        self.userPersonalization = upPassThrough
        self.sqlDb = dbPassThrough
        self.allFileToCompress = allFileToCompress

        ##### CONST FOR USER PERSONALIZATION #####
        self.allResampling = {0: "Nearest", 1: "LANCZOS", 2: "Bilinear", 3: "Bicubic",
                            4: "Box", 5: "Hamming", 6: "MKS2013", 7: "MKS2021"}
        self.defaultSavePath = os.path.join(os.environ["USERPROFILE"], "Downloads")

        ##### CONST FOR FILE DETAIL #####
        self.photoCategoryTableModel = QStandardItemModel(self)
        self.photoCategoryHeaderLabel = ["Format", "Jumlah Foto"]
        self.photoCategoryHeaderWidth = [80, 90]

        ##### Infograph that user didn't need to interact with #####
        self.allLineEdit = [self.readyCompress, self.cancelledPhoto, self.rejectedPhoto, self.megaPixel, self.photoQuality, self.saveLocation,
                            self.saveFormat, self.hapusFileAsli, self.resamplingAlgorithm]
        
        ##### Call Init First
        self.initGUI()
        self.initUserSettings()
        self.initPhotoSummary()

        ##### Signal & Slots #####
        self.changeSettings.clicked.connect(self.openPersonalizationSettings)
        self.continueCompression.clicked.connect(self.onFinishedReview)

    ##### INIT CODE #####
    def initGUI(self):
        """Persiapkan beberapa pengaturan GUI untuk meningkatkan fungsionalitas dan UX"""
        self.setWindowTitle("Konfirmasi Kompresi File")
        self.setWindowIcon(QIcon(":/ai_appDefaultIcon"))
        for qObject in self.allLineEdit:
            qObject.setReadOnly(True)

        self.photoCategory.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.photoCategory.setModel(self.photoCategoryTableModel)
        self.photoCategory.verticalHeader().setVisible(False)
        self.photoCategoryTableModel.setHorizontalHeaderLabels(self.photoCategoryHeaderLabel)
        for i, width in enumerate(self.photoCategoryHeaderWidth):
            self.photoCategory.setColumnWidth(i, width)
    
    def initUserSettings(self):
        """Persiapkan dan tampilkan pengaturan pengguna yang disettings"""
        self.megaPixel.setValue(self.userPersonalization.getUserConfig('compressSettings',0))
        self.photoQuality.setValue(self.userPersonalization.getUserConfig('compressSettings',1))
        self.saveLocation.setText(self.userPersonalization.getUserConfig('compressSettings',2))
        self.resamplingAlgorithm.setText(self.allResampling[self.userPersonalization.getUserConfig('compressSettings', 5)])
        self.resamplingAlgorithm.setText(self.allResampling[self.userPersonalization.getUserConfig('compressSettings', 5)])

        deleteOriFile = bool(self.userPersonalization.getUserConfig('compressSettings',4))
        if deleteOriFile == True:
            self.hapusFileAsli.setText("File Asli Akan Dihapus!")
        else:
            self.hapusFileAsli.setText("File Asli dipertahankan")
        self.saveFormat.setText(self.userPersonalization.getUserConfig('compressSettings', 3))

        if self.saveLocation.text() == self.defaultSavePath:
           self.saveLocation.setToolTip("Folder default di 'Downloads/[Compressed-Tanggal]' untuk menyimpan hasil kompresi.")

    def initPhotoSummary(self):
        """Persiapkan dan tampilkan ringkasan file foto yang ingin dikompresi"""
        _rejected0 = self.sqlDb.selectQuery(
            querySQL="SELECT COUNT(*) FROM photoRejectedTable"
        )
        _rejected1 = self.sqlDb.selectQuery(
            querySQL="SELECT COUNT(*) FROM verifyFileTable WHERE isSupported != 1 OR isNotCorrupted != 1 OR isNotVirus != 1"
        )
        _cancelled = self.sqlDb.selectQuery(
            querySQL="SELECT COUNT(*) FROM photoCancelledTable"
        )
        _fileFormat = self.sqlDb.selectQuery(
            querySQL="SELECT fileFormat FROM verifyFileTable WHERE isSupported = 1 AND isNotCorrupted = 1 AND isNotVirus = 1"
        )
        _allFileFormat = dict(Counter([fExt[0] for fExt in _fileFormat]))
        rejectedFile = _rejected0[0][0] + _rejected1[0][0]
        cancelled = _cancelled[0][0]

        self.rejectedPhoto.setText(f"{rejectedFile} Foto")
        self.cancelledPhoto.setText(f"{cancelled} Foto")
        if len(self.allFileToCompress) > 0 and len(_allFileFormat) > 0:
            self.readyCompress.setText(f"{len(self.allFileToCompress)} Foto")
            for photoFormat, jumlah in _allFileFormat.items():
                self.photoCategoryTableModel.appendRow(
                    [makeStandardItem(photoFormat),
                    makeStandardItem(str(jumlah))]
                )
        
        else:
            self.readyCompress.setText("Tidak ada foto")
            self.continueCompression.setDisabled(True)
            MM_.showMsg(self, "Oops... Belum Ada Nih!",
            "Belum ada foto yang siap untuk dikompresi. Silahkan cek kembali ya!")
    
    def openPersonalizationSettings(self):
        """Buka pengaturan personalisasi pengguna"""
        _w = WM_.openWindow(PengaturanKompresi, self.userPersonalization)
        self.closeWindow()

    def onFinishedReview(self):
        """Saat pengguna sudah yakin ingin lanjut"""
        jawaban = MM_.showMsg(self, "Konfirmasi Anda... Silahkan!", "Apakah Anda yakin ingin melajutkan menuju proses kompresi foto? Proses kompresi tidak akan dapat dihentikan setelah dimulai.", 
                                QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if jawaban == QMessageBox.Yes:
            self.doneAction.emit()
            self.closeWindow()

    def closeWindow(self):
        """Fungsi official Window Manager Instance untuk menutup jendela"""
        WM_.closeWindow(CompressConfirmation)

    def closeEvent(self, event):
        self.closeWindow()

class KonfirmasiHapusHasil(QMainWindow, deleteConfirmation.Ui_MainWindow):
    """Jendela hapus file khusus buat tabel hasil kompresi (compressTable)"""
    def __init__(self, sqlTableRecord:QSqlRecord, dbPassThrough:backend.QNativeFileDatabase):
        super().__init__()
        self.setupUi(self)

        ##### Window Icon Const #####
        self.appIcon = ':/ai_appDefaultIcon'
        self.folderIcon = ':/hs_revealFile1'
        self.fileLineEdit = {self.filePath0: self.file0Explorer,
                             self.filePath1: self.file1Explorer}

        ##### Const For File Identity Get and Deletion #####
        self.sqlDb = dbPassThrough
        self.sqlTableRecord = sqlTableRecord

        ##### Variable for Reveal File #####
        self.currentClickedFolderButton = 0

        ##### Init Call #####
        self.initGUI()
        self.initData()

        ##### Signal & Slots #####
        self.deleteRealFile.clicked.connect(self.onDeleteRealFileChecked)
        self.file0Explorer.clicked.connect(self.revealFilePath0)
        self.file1Explorer.clicked.connect(self.revealFilePath1)
        self.cancel.clicked.connect(self.closeWindow)

    def initGUI(self):
        """Persiapkan tampilan GUI"""
        self.setWindowTitle("Konfirmasi Penghapusan Hasil")
        self.setWindowIcon(QIcon(self.appIcon))
        self.fileName.setReadOnly(True)
        for lineEdit, pushButton in self.fileLineEdit.items():
            lineEdit.setReadOnly(True)
            pushButton.setIcon(QIcon(self.folderIcon))

    def initData(self):
        """Persiapkan Data yang ingin ditunjukkan kepada user"""
        self.fileName.setText(self.sqlTableRecord.value("fileName"))
        self.filePath0.setText(self.sqlTableRecord.value("fileDir"))
        self.filePath1.setText(self.sqlTableRecord.value("savePath"))
    
    def revealFilePath0(self):
        """Reveal filePath0 (lokasi file asli di explorer)"""
        self.currentClickedFolderButton = 0
        self.revealFileOnFe()

    def revealFilePath1(self):
        """Reveal filePath1 (lokasi file hasil kompresi)"""
        self.currentClickedFolderButton = 1
        self.revealFileOnFe()
    
    def revealFileOnFe(self):
        """Fungsi untuk menampilkan file di explorer sambil di highlight"""
        filePath = self.filePath0.text() if self.currentClickedFolderButton == 0 else self.filePath1.text()
        if sys.platform == "win32":
            subprocess.run(["explorer", "/select,", f"{filePath}"])

        else:
            try:
                subprocess.run(["xdg-open", os.path.dirname(fileDir)])

            except Exception:
                MM_.showMsg(self, "Oops... Ada Yang Tidak Beres",
                            f"100% BUKAN kesalahan Anda... Tetapi sepertinya platform Anda/API belum mendukung hal ini. Catat detail ini dan hubungi pengembang:\nCommand: 'xdg-open' status FAILED\nOS: 'Unknown' defined as '{sys.platform}'",
                            QMessageBox.Icon.Critical)

    def onDeleteRealFileChecked(self):
        """Respons saat pengguna mau menghapus file hasil kompresi di disk"""
        if self.deleteRealFile.isChecked():
            self.deleteRealFile.setChecked(False)
            jawaban = MM_.showMsg(self, "Konfirmasi Penghapusan",
                                    f"FILE HASIL KOMPRESI: [{self.filepath1.text()}] akan dihapus dari disk Anda tanpa melewati tempat sampah. Lanjutkan?",
                                    QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if jawaban == QMessageBox.Yes:
                self.deleteRealFile.setChecked(True)

        else:
            self.deleteRealFile.setChecked(False)

    def doneChanged(self):
        """Ketika pengguna konfirmasi"""
        self.sqlDb.executeQuery(
            querySQL="DELETE FROM compressedFileTable WHERE savePath = ?",
            params=(self.filePath1.text(),)
        )
        if self.deleteRealFile.isChecked():
            try:
                if os.path.isfile(self.filePath1.text()):
                    os.remove(self.filePath1.text())
            
            except Exception:
                MM_.showMsg(self, "Kegagalan Menghapus File Asli",
                         f"Sistem gagal menghapus file {self.filePath1.text()} karena permasalahan izin sistem. Silahkan lakukan secara mandiri!",
                         QMessageBox.Icon.Warning)

        self.closeWindow()

    def closeWindow(self):
        """Fungsi official WMInstance untuk menutup jendela"""
        WM_.closeWindow(KonfirmasiHapusHasil)
    
    def closeEvent(self, event):
        event.ignore()
        self.closeWindow()

class TentangAplikasi(QMainWindow, aboutApp.Ui_MainWindow):
    """Tentang aplikasi"""
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("Tentang Aplikasi - Compress File v2.0")

        ##### WINDOW CONST #####
        self.githubLink = "https://github.com/Hattaakim/Compress-Photo"

        ##### INIT THE GUI
        self.initGUI()

        ##### Signal & Slots
        self.hattaakimGitHubIcon.clicked.connect(self.openHattaakimGit)

    def initGUI(self):
        """Persiapkan tampilan GUI"""
        self.setWindowIcon(QIcon(":/ai_appDefaultIcon"))
        appIcon = QPixmap(":/ai_appDefaultIcon")
        appIconResize = appIcon.scaled(
            self.appIcon.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
        self.appIcon.setPixmap(appIconResize)
        self.hattaakimGitHubIcon.setIcon(QIcon(":/aw_gitProfile"))
    
    def openHattaakimGit(self):
        """Fungsi yang ditrigger saat hattaakimGithubicon dipencet"""
        jawaban = MM_.showMsg(self, "Pengalihan", "Anda akan dialihkan menuju konten web untuk membuka situs Github milik Hattaakim. Lanjutkan?", 
                              QMessageBox.Icon.Question, QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if jawaban == QMessageBox.Yes:
            webbrowser.open_new(self.githubLink)

    def closeEvent(self, event):
        self.hide()

if __name__ == "__main__":
    app = SingleInstance(sys.argv)
    MM_ = MessageBoxManager()
    if app.isRunning:
        MM_.showMsg(None, "Informasi",
                    "Aplikasi sudah berjalan di perangkat Anda. Silahkan cek kembali!",
                    QMessageBox.Icon.Information, QMessageBox.StandardButton.Ok)
        sys.exit(0)

    else:
        app.setQuitOnLastWindowClosed(False)
        WM_ = WindowManager()
        firstPage = WM_.openWindow(HomeScreen)
        firstPage.raise_()
        app.exec()
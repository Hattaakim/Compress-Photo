from PySide6.QtSql import QSqlDatabase, QSqlQuery
from PySide6.QtCore import QDir, QFile, QSettings, QStandardPaths, QTextStream
import os, json, platform, gc, pillow_heif, ctypes, secrets, keyring
from typing import Literal
from ctypes import wintypes
from PIL import Image
from string import ascii_lowercase, ascii_uppercase, digits
from keyring.backends import Windows, SecretService
from managedModule import vpiEncryption

pillow_heif.register_heif_opener()
osType = platform.system()
keyring.core.set_keyring(
    keyring=Windows.WinVaultKeyring() if platform.system().lower() == "windows" else SecretService.Keyring()
)

###### QtClass-Related Systems ######
class QNativeFileDatabase:
    """Qt Native Setting For Maintaining Database"""
    def __init__(self, dbPath):
        self.dbPath = dbPath
        self.fileDatabase = QSqlDatabase.addDatabase("QSQLITE", connectionName="compressPhoto")
        self.fileDatabase.setDatabaseName(self.dbPath)
        self.fileDatabase.open()

        self.dbQuery = QSqlQuery(db=self.fileDatabase)
        self.qCreateTable = [
"""CREATE TABLE IF NOT EXISTS newFileTable(id INTEGER PRIMARY KEY, fileName TEXT NOT NULL, 
fileDir TEXT NOT NULL, fileExt TEXT NOT NULL)""",

"""CREATE TABLE IF NOT EXISTS newFolderTable(id INTEGER PRIMARY KEY, folderName TEXT NOT NULL, folderPath TEXT NOT NULL)""",

"""CREATE TABLE IF NOT EXISTS fileJobTable(id INTEGER PRIMARY KEY, fileName TEXT NOT NULL, 
fileDir TEXT NOT NULL, fileExt TEXT NOT NULL)""",

"""CREATE TABLE IF NOT EXISTS verifyFileTable(id INTEGER PRIMARY KEY, fileName TEXT NOT NULL, fileDir TEXT NOT NULL, 
fileExt TEXT NOT NULL, fileFormat TEXT DEFAULT '-', isSupported INTEGER DEFAULT 0, isNotCorrupted INTEGER DEFAULT 0, 
isNotVirus INTEGER DEFAULT 0, fileSize0 FLOAT DEFAULT 0.00)""",

"""CREATE TABLE IF NOT EXISTS compressedFileTable(
id INTEGER PRIMARY KEY, fileName TEXT NOT NULL, fileDir TEXT NOT NULL, fileExt TEXT NOT NULL, fileFormat TEXT NOT NULL, 
isSupported INTEGER NOT NULL, isNotCorrupted INTEGER NOT NULL, isNotVirus INTEGER NOT NULL, fileSize0 FLOAT NOT NULL, 
fileSize1 FLOAT DEFAULT 0.00, sizeReduced FLOAT DEFAULT 0.00, compressStatus INTEGER DEFAULT 0, savePath TEXT DEFAULT '-', 
isDeleted INTEGER DEFAULT 0)""",

"""CREATE TABLE IF NOT EXISTS photoRejectedTable(id INTEGER PRIMARY KEY, fileName TEXT NOT NULL, 
fileDir TEXT NOT NULL, fileExt TEXT NOT NULL, fileFormat TEXT NOT NULL, isSupported INTEGER NOT NULL,
isNotCorrupted INTEGER NOT NULL, isNotVirus INTEGER NOT NULL, dateRejected TEXT DEFAULT '~')""",

"""CREATE TABLE IF NOT EXISTS photoCancelledTable(id INTEGER PRIMARY KEY, fileName TEXT NOT NULL, fileDir TEXT NOT NULL, 
fileExt TEXT NOT NULL, dateDeleted TEXT DEFAULT '~')"""
        ]
        for qSql in self.qCreateTable:
            self.dbQuery.exec(qSql)

    def executeQuery(self, querySQL, params=None, isMultipleParams=False):
        self.fileDatabase.transaction()
        self.dbQuery.prepare(querySQL)

        def runExec():
            if self.dbQuery.exec():
                self.fileDatabase.commit()
                return True

            else:
                self.fileDatabase.rollback()
                return False

        if params:
            if isMultipleParams:
                for nPrm in params:
                    for v in nPrm:
                        self.dbQuery.addBindValue(v)
                    if not runExec():
                        raise Exception(f"DB Rollback Success: {self.dbQuery.lastError().text()}")

            elif not isMultipleParams:
                for v in params:
                    self.dbQuery.addBindValue(v)
                if not runExec():
                    raise Exception(f"DB Rollback Success: {self.dbQuery.lastError().text()}")

        else:
            if not runExec():
                raise Exception(f"DB Rollback Success: {self.dbQuery.lastError().text()}")

    def selectQuery(self, querySQL):
        self.dbQuery.prepare(querySQL)
        if not self.dbQuery.exec():
            raise Exception(f"Select Error: {self.dbQuery.lastError().text()}")
        _result = []
        while self.dbQuery.next():
            _result.append(tuple(
                self.dbQuery.value(i) for i in range(self.dbQuery.record().count())
            ))
        return _result

    def closeDatabase(self):
        """Menutup seluruh koneksi database dengan damai"""
        self.fileDatabase.commit()
        self.fileDatabase.close()
        QSqlDatabase.removeDatabase("compressPhoto")
        del self.fileDatabase

class QNativeBootStart:
    """Qt Native Setting for Start On Boot"""
    def __init__(self, appPathPassThrought):
        self.appName = "Compress Photo"
        self.appFullPath = QDir.toNativeSeparators(
            os.path.join(appPathPassThrought, "Compress Photo.exe")
        )
        self.osType = platform.system()
        self.qtRegSettings = None

        if self.osType == "Windows":
            self.qtRegSettings = QSettings(
                r"HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run",
                QSettings.Format.NativeFormat
            )

        elif self.osType == "Linux":
            configDir = QStandardPaths.writableLocation(
                QStandardPaths.StandardLocation.GenericConfigLocation
            )
            autoStartDir = f"{configDir}/autostart"
            QDir().mkpath(autoStartDir)
            self.linuxAutoStartFp = f"{autoStartDir}/{self.appName}.desktop"
            self.linuxAutoStartItem = ['[Desktop Entry]', 'Type=Application', f'Name={self.appName}',
                                       f'Exec="{self.appFullPath}" --sil-start','Terminal=false', 'X-GNOME-Autostart-enabled=true']

    def enableAutoStart(self):
        """By Enabling auto start, app can start at every booting"""
        if self.osType == "Windows":
            self.qtRegSettings.setValue(self.appName, f'"{self.appFullPath}" --sil-start')

        elif self.osType == "Linux":
            file = QFile(self.linuxAutoStartFp)
            if file.open(QFile.OpenModeFlag.WriteOnly | QFile.OpenModeFlag.Text):
                out = QTextStream(file)
                for cfg in self.linuxAutoStartItem:
                    out << f"{cfg}\n"
                file.close()

    def disableAutoStart(self):
        """By disabling auto start, app wasn't able to start at boot anymore"""
        if self.osType == "Windows":
            self.qtRegSettings.remove(self.appName)

        elif self.osType == "Linux":
            QFile.remove(self.linuxAutoStartFp)

###### PythonNative-Related Class ######
class UserPersonalization:
    def __init__(self, appPathPassThrough):
        #### GLOBAL CONST FOR JSON FILE
        self.maindir = QDir.toNativeSeparators(appPathPassThrough)
        self.configDir = os.path.join(self.maindir, "data")
        self.configFile = os.path.join(self.configDir, "config.json")

        self.userConfigurationStruct = {
            "perfAndSystems": ["threadUsageMode", "threadUsageUserDefinied",
                               "autoStartEnabled", "minimizeTrayEnabled"],
            "compressSettings": ["megaPixel", "compressRatio", "saveLoc", "saveFormat", "deleteOriFile", "resamplingAlgorithm"],
            "dbAndSecurity": ["dbSaveMode", "encyEnabled"]
        }
        self.userConfigurationCache = None

        #### INITIALIZE THE APP CONFIG FOR THE FIRST TIME
        self.onFirstRun()
        self.cacheUserSettings()

    #### INIT CODE ####
    def cacheUserSettings(self):
        """Set cache pengaturan pengguna"""
        fPtr = open(self.configFile, "r")
        self.userConfigurationCache = json.load(fPtr)
        fPtr.close()

    def onFirstRun(self):
        """Fungsi untuk mendeteksi/menciptakan file config saat aplikasi baru berjalan"""
        defaultConfigStruct = {
            "perfAndSystems": {"threadUsageMode": 1, "threadUsageUserDefinied": 0,
                               "autoStartEnabled": 0, "minimizeTrayEnabled": 0},
            "compressSettings": {"megaPixel": 12, "compressRatio": 85, "saveLoc": "default",
                                 "saveFormat": "JPEG", "deleteOriFile": 0, "resamplingAlgorithm": 1},
            "dbAndSecurity": {"dbSaveMode": 0, "encyEnabled": 0}
        }
        if not os.path.isfile(self.configFile): # rewrite the config if not found
            os.makedirs(self.configDir, exist_ok=True)
            fPtr = open(self.configFile, "w")
            json.dump(defaultConfigStruct, fPtr)
            fPtr.close()

    #### API Call Start From Here ####
    def editUserConfig(self,
                       which:Literal['perfAndSystems',
                                     'compressSettings',
                                     'dbAndSecurity'],
                       index:int, newVal):
        """Fungsi untuk mengedit user config berdasarkan (key, index ke?)"""
        self.userConfigurationCache[which][
            self.userConfigurationStruct[which][index]
        ] = newVal
        fPtr = open(self.configFile, "w")
        json.dump(self.userConfigurationCache, fPtr)
        fPtr.close()
        self.cacheUserSettings()

    def getUserConfig(self, 
                      which:Literal['perfAndSystems', 
                                    'compressSettings', 
                                    'dbAndSecurity'], 
                      index:int):
        """Fungsi untuk mendapatkan user config berdasarkan (key, index ke?)"""
        return self.userConfigurationCache[which][
            self.userConfigurationStruct[which][index]
        ]

    def getPath(self):
        """DEPRECIATED: Fungsi untuk mendapatkan path config file"""
        return self.configFile

#### PYTHON NATIVE RELATED FUNCTION
def verifyImageFile(filePath):
    """return nama file, ukuran awal, ekstensi file, format file, dukungan, tidak corrupt, bukan virus (0 uncheck 1 true 2 false)"""
    namaFile = ""
    ukuranAwal = 0
    ekstensiFile = "!"
    formatFile = "!"
    dukunganFile = 0
    tidakCorrupt = 0
    bukanVirus = 0

    ###### Constant ######
    supportedExtension = ['.jpg', '.jpeg', '.png', '.webp', 'mpo', '.heic', '.heif']
    supportedFormat = ['JPG', 'JPEG', 'PNG', 'WEBP', 'MPO', 'HEIC', 'HEIF']

    ###### First Step adalah Cek Nama dan Ukuran File ######
    namaFile = os.path.basename(filePath)
    ukuranAwal = os.path.getsize(filePath)

    try:
        imgPtr = Image.open(filePath)
        imgFormat = imgPtr.format

        ###### Second Step adalah PIL.Image.Load() dengan .verify() #######
        imgPtr.verify()
        if imgPtr:
            imgPtr.close()
        tidakCorrupt = 1

        imgPtr = Image.open(filePath)
        imgPtr.load()
        if imgPtr:
            imgPtr.close()
        bukanVirus = 1

        ###### Third Step adalah cek Format gambar ######
        fExtension = os.path.splitext(filePath)[1].lower()
        if fExtension in supportedExtension:
            if imgFormat in supportedFormat:
                ekstensiFile = fExtension
                formatFile = imgFormat
                dukunganFile = 1

            else:
                formatFile = "✗ (Tidak Didukung)"
        else:
            ekstensiFile = "✗ (Tidak Didukung)"

    except (IOError, SyntaxError):
        dukunganFile = 2
        tidakCorrupt = 2

    except (Image.DecompressionBombWarning, Image.DecompressionBombError):
        bukanVirus = 2

    return (ekstensiFile, formatFile, dukunganFile, tidakCorrupt, bukanVirus, ukuranAwal, namaFile)

def returnAllFileFromPath(dirs:list, conn):
    """Return a list of file from a dir, also verify is file exists and file in valid image extension"""
    allFile = []
    validExt = ['.jpg', '.jpeg', '.png', '.webp', 'mpo', '.heic', '.heif']
    for dir in dirs:
        for root, _, files in os.walk(dir):
            for file in files:
                fullPath = os.path.join(root, file)
                if os.path.isfile(fullPath) and os.path.splitext(fullPath)[1].lower() in validExt:
                    allFile.append(os.path.normpath(os.path.join(root, file)))
                else:
                    pass
    conn.send(allFile)
    conn.close()

def filterRedundantPath(listOfPath):
    """Untuk menyortir sebuah list of path yang kusut menjadi terstruktur agar tidak menghabiskan waktu CPU untuk walk ke path kusut"""
    uniquePath = {os.path.normpath(path) for path in listOfPath}
    sortedPath = sorted(uniquePath)
    finalPath = []

    for path in sortedPath:
        isRedundant = False
        for parent in finalPath:
            if parent.startswith(parent + os.sep):
                isRedundant = True
                break
        if not isRedundant:
            finalPath.append(path)
    return finalPath

def generateStrongPass(length:int=512):
    return ''.join(secrets.choice(ascii_lowercase + ascii_uppercase + digits) for _ in range(length))

def getKeyringPass():
    svcName = "Compress File"
    userName = "Compress File"
    if keyring.get_password(svcName, userName) == None:
        keyring.set_password(svcName, userName, generateStrongPass(512))
    return keyring.get_password(svcName, userName)

def frEncyFunct(dbFile, keyringPass, conn):
    """Fungsi untuk mengecek kondisi file hasil dekripsi dan
    mengenkripsi database bila memang keamanan db dinyalakan
    [return -> encyStat, exceptionIfExists]"""
    veInstance = vpiEncryption.VPIEncryption(dbFile)
    veInstance.initEncryptionData()
    if os.path.isfile(dbFile):
        try:
            veInstance.encryptFile(keyringPass, deleteOriFile=True)
            conn.send((1, None))
        except Exception as e:
            conn.send((0, f"{e}"))

    else:
        for _, encyFile in veInstance.encryptionData.items():
            if os.path.isfile(encyFile):
                os.remove(encyFile)
        conn.send((2, None))
    conn.close()

def frDecyFunct(dbFile, keyringPass, conn):
    """Fungsi untuk mengecek kondisi enkripsi dan mendekripsi
    file database bila file database memang dienkripsi
    [return -> decyStat, exceptionIfExists]"""
    veInstance = vpiEncryption.VPIEncryption(dbFile)
    veInstance.initEncryptionData()

    _encyFile = 0
    for _, encyFile in veInstance.encryptionData.items():
        _encyFile += 1 if os.path.isfile(encyFile) else 0
    if _encyFile == 3:
        try:
            veInstance.decryptFile(keyringPass)
            conn.send((1, None))
        except Exception as e:
            conn.send(2, f"{e}")
    else:
        conn.send((0,None))
    conn.close()

##### DO NOT CHANGE WITH NO REASON #####
# WINDOWS C_API CODE
# FOR WINDOWS ONLY
# LINUX NGGAK SUPPORT YA
class Process_pPState(ctypes.Structure):
    """Pointer Power Throttling State"""
    _fields_ = [
        ('Version', wintypes.ULONG),
        ('ControlMask', wintypes.ULONG),
        ('StateMask', wintypes.ULONG)
    ]

class WinAPIError(Exception):
    def __init__(self, messages, error:int):
        self.errorCode = {5: "Akses Ditolak (Kurang izin sistem)",
                          87: "Mode hemat daya EcoQoS tetap diterapkan, namun statusnya tidak dapat diverifikasi secara otomatis pada versi Windows ini.",
                          6: "Kesalahan penanganan Handle"
        }
        super().__init__(f"{messages}: {self.errorCode.get(error, "Kesalahan Tidak Diketahui (Hubungi Developer Segera)")}")

class ecoQOS:
    def __init__(self):
        self.kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)

        self.allPriorityClass = {0: 0x00000040,
                                 1: 0x20}

    def setPowerMode(self, priorityClass:Literal[0,1]):
        if priorityClass == 0:
            gc.set_threshold(100,5,5)
            gc.collect()

        elif priorityClass == 1:
            gc.set_threshold(700,10,10)
            gc.collect()

        PP_THROOTLING_EXEC_SPEED = 0x1 if priorityClass == 0 else 0x0
        PP_THROOTLING_VER = 1
        PPThrootling = 4
        PROCESS_QUERY_INFORMATION = 0X0400
        PROCESS_SET_INFORMATION = 0X0200
        PRIORITY_CLASS=self.allPriorityClass[priorityClass]

        self.kernel32.SetProcessInformation.argtypes = (wintypes.HANDLE, 
                                                        wintypes.DWORD, 
                                                        wintypes.LPVOID, 
                                                        wintypes.DWORD)
        self.kernel32.SetProcessInformation.restype = wintypes.BOOL
        self.kernel32.OpenProcess.argtypes = (wintypes.DWORD, 
                                              wintypes.BOOL, 
                                              wintypes.DWORD)
        self.kernel32.OpenProcess.restype = wintypes.HANDLE

        pid = self.kernel32.GetCurrentProcessId()
        pPState = Process_pPState()
        pPState.Version = PP_THROOTLING_VER
        pPState.ControlMask = PP_THROOTLING_EXEC_SPEED
        pPState.StateMask = PP_THROOTLING_EXEC_SPEED

        hProcess = self.kernel32.OpenProcess(PROCESS_QUERY_INFORMATION|PROCESS_SET_INFORMATION, False, pid)
        if hProcess == 0:
            raise WinAPIError(f"Gagal membuka proses {pid}", ctypes.get_last_error())

        setPriority = self.kernel32.SetPriorityClass(hProcess, PRIORITY_CLASS)
        if not setPriority:
            raise WinAPIError(f"Gagal menyetel prioritas aplikasi", ctypes.get_last_error())

        setProcessInfo = self.kernel32.SetProcessInformation(hProcess, PPThrootling,
                                                                ctypes.byref(pPState), ctypes.sizeof(pPState))
        if not setProcessInfo:
            raise WinAPIError(f"Gagal menyetel informasi proses ECO", ctypes.get_last_error())

        pPState.ControlMask = 0
        pPState.StateMask = 0

        getProcessInfo = self.kernel32.GetProcessInformation(hProcess, PPThrootling,
                                                             ctypes.byref(pPState), ctypes.sizeof(pPState))
        if not getProcessInfo:
            raise WinAPIError(f"Gagak memverifikasi status ecoQOS", ctypes.get_last_error())
        
        self.kernel32.CloseHandle(hProcess)
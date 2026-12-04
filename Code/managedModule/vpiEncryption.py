from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.backends import default_backend
import os

class VPIEncryption():
    """Fungsi legendaris untuk enkripsi berlapis dengan fitur AES 256 + RSA 4096"""
    def __init__(self, fileDir):
        self.fileDir = os.path.normpath(fileDir)
        self.encryptionData = {
            "encryptedBinary": "",
            "encryptedAESKey": "",
            "rsaKey": ""
        }

    def initEncryptionData(self):
        """Fungsi untuk mempersiapkan data enkripsi
        fileDir both untuk yang mau dienkripsi dan file binary enkripsi"""
        fileName = os.path.splitext(self.fileDir)[0]
        self.encryptionData["encryptedBinary"] = os.path.normpath(f"{fileName}.kompresiFileDb")
        self.encryptionData["encryptedAESKey"] = os.path.normpath(f"{fileName}.aesKeyDoNotDelete")
        self.encryptionData["rsaKey"] = os.path.normpath(f"{fileName}.rsaHashDoNotDelete")

    def encryptFile(self, pwForPrivateKey="244466666", deleteOriFile:bool=False):
        """Fungsi untuk mengenkripsi sebuah file"""
        ##### CONST FOR AES #####
        aesKey, ivKey = os.urandom(32), os.urandom(12)

        ##### READ FILE BYTES #####
        fPtr = open(self.fileDir, 'rb')
        fBin = fPtr.read()
        fPtr.close()

        ##### ENCRYPT FILE BYTES AND WRITE THE RESULT INTO .kompresiFileDb #####
        aesEncryptor = Cipher(algorithm=algorithms.AES(aesKey), mode=modes.GCM(ivKey),
                              backend=default_backend()).encryptor()
        aesEncryptedBytes = ivKey + (aesEncryptor.update(fBin) + aesEncryptor.finalize()) + aesEncryptor.tag
        fPtr = open(self.encryptionData["encryptedBinary"], 'wb')
        fPtr.write(aesEncryptedBytes)
        fPtr.close()

        ##### ENCRYPT aesKey USING RSA 4096 #####
        rsaPrivateKey = rsa.generate_private_key(65537, 4096, default_backend())
        rsaPublicKey = rsaPrivateKey.public_key()
        encryptedAESKey = rsaPublicKey.encrypt(plaintext=aesKey, 
                                               padding=padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                                                                    algorithm=hashes.SHA256(),
                                                                    label=None))
        fPtr = open(self.encryptionData["encryptedAESKey"], 'wb')
        fPtr.write(encryptedAESKey)
        fPtr.close()

        ##### RSA PRIVATE KEY + PASSSWORD #####
        rsaPrivateKeyWithPw = rsaPrivateKey.private_bytes(encoding=serialization.Encoding.PEM,
                                                          format=serialization.PrivateFormat.PKCS8,
                                                          encryption_algorithm=serialization.BestAvailableEncryption(pwForPrivateKey.encode('utf-8')))
        fPtr = open(self.encryptionData["rsaKey"], 'wb')
        fPtr.write(rsaPrivateKeyWithPw)
        fPtr.close()

        if deleteOriFile == True:
            os.remove(self.fileDir)

    def decryptFile(self, pwForPrivateKey="2444555555"):
        """Fungsi untuk mendekripsi file"""

        ##### Get The rsaPrivateKey first #####
        fPtr = open(self.encryptionData["rsaKey"], 'rb')
        rsaPrivateKeyWithPwBytes = fPtr.read()
        fPtr.close()
        rsaPrivateKey = serialization.load_pem_private_key(data=rsaPrivateKeyWithPwBytes, 
                                                           password=pwForPrivateKey.encode('utf-8'))

        ##### Decrypting AES KEY #####
        fPtr = open(self.encryptionData["encryptedAESKey"],'rb')
        encryptedAESKey = fPtr.read()
        fPtr.close()
        aesKey = rsaPrivateKey.decrypt(ciphertext=encryptedAESKey,
                                       padding=padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                                                            algorithm=hashes.SHA256(), label=None))

        ##### WITH THE AES KEY ALREADY DECRYPTED, WE CAN DECRYPT THE DB #####
        fPtr = open(self.encryptionData["encryptedBinary"], 'rb')
        encryptedFBin = fPtr.read()
        fPtr.close()

        ivKey = encryptedFBin[:12]
        encryptedData = encryptedFBin[12:-16]
        encryptorIntegrityTag = encryptedFBin[-16:]

        aesDecryptor = Cipher(algorithm=algorithms.AES(aesKey),
                              mode=modes.GCM(ivKey, encryptorIntegrityTag),
                              backend=default_backend()).decryptor()
        fBin = aesDecryptor.update(encryptedData) + aesDecryptor.finalize()

        fPtr = open(self.fileDir, 'wb')
        fPtr.write(fBin)
        fPtr.close()
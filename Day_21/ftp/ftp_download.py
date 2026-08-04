from ftplib import FTP

HOST = "ftp.dlptest.com"
USERNAME = "dlpuser"
PASSWORD = "rNrKYTX9g7z3RgJRmxWuGHbeu"

try:

    ftp = FTP(HOST)

    ftp.login(USERNAME, PASSWORD)

    print("Connected Successfully")

    print("\nFiles on FTP Server:\n")

    ftp.retrlines("LIST")

    ftp.quit()

except Exception as e:

    print(e)
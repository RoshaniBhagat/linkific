import paramiko

HOST = "your_host"

USERNAME = "username"

PASSWORD = "password"

try:

    transport = paramiko.Transport((HOST,22))

    transport.connect(
        username=USERNAME,
        password=PASSWORD
    )

    sftp = paramiko.SFTPClient.from_transport(
        transport
    )

    print("Connected to SFTP Server")

    # Example
    # sftp.get("/remote/file.csv","local.csv")

    sftp.close()

    transport.close()

except Exception as e:

    print(e)
# clientside
# app where you can manage your servers

import asyncio
import os
import sys
import json
import time
import pillow
import paramiko
import flet


##ssh usage
#ssh = paramiko.SSHClient()
#ssh.connect(server, username=username, password=password)
#ssh_stdin, ssh_stdout, ssh_stderr = ssh.exec_command(cmd_to_execute)

#sftp(also paramiko): https://docs.paramiko.org/en/latest/api/sftp.html


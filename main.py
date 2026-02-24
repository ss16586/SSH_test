import paramiko
from typing import Optional, Tuple
# SSH Test Interface derived from paramiko.SSHClient
class SSH_test_interface(paramiko.SSHClient):
    def __init__(
            self,
            hostname : str,
            username: str,
            password: Optional[str] = None,
            port: int = 22,
            key_file: Optional[str] = None,
            timeout: int = 10,
                  ):
        self.hostname = hostname
        self.username = username
        self.password = password
        self.port = port
        self.key_file = key_file
        self.timeout = timeout
        super().__init__()
        self.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    def connect_to_host(self) -> None: # connect to the specific IP host name 
        try:
            if self.key_file:
                self.connect(
                    hostname=self.hostname,
                    port=self.port,
                    username=self.username,
                    key_filename=self.key_file,
                    timeout=self.timeout,
                )
            else:
                self.connect(
                    hostname=self.hostname,
                    port=self.port,
                    username=self.username,
                    password=self.password,
                    timeout=self.timeout,
                )

        except Exception as e:
            raise ConnectionAbortedError(f"failed to connect to : {self.hostname} {e}")
        
    def execute_command(self,command: str) -> Tuple[str, str, int]:
        try:
            stdin, stdout, stderr = self.exec_command(command)

            exit_status = stdout.channel.recv_exit_status()
            output = stdout.read().decode().strip
            error = stderr.read().decode().strip
            return output, error, exit_status
        
        except Exception as e:
            raise RuntimeError(f"Failed to execute command {command} : {e}")
        
    def close_connection(self) -> None:
        self.close()
        print(f"connection to {self.hostname} closed.")

ssh_obj= SSH_test_interface(hostname="192.168.0.1", username="shubham", password="shubham123")
ssh_obj.connect_to_host()
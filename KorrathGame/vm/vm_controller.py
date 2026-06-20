import paramiko
import time

class VMController:
    def __init__(self):
        self.ssh = paramiko.SSHClient()
        self.ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        self.connecte = False
    
    def connecter(self, retries=5):
        for i in range(retries):
            try:
                self.ssh.connect(
                    hostname="localhost",
                    port=2222,
                    username="ghost-7",
                    password="leonoakorrath",
                    timeout=5
                )
                self.connecte = True
                print("VM connectée ✅")
                return True
            except Exception as e:
                print(f"Tentative {i+1}/{retries} : {str(e)}...")
                time.sleep(3)
        return False
    
    def executer(self, commande: str) -> dict:
        if not self.connecte:
            return {"output": "", "erreur": "VM non connectée", "code": 1}
        
        if not commande.strip():
            return {"output": "", "erreur": "no such command", "code": 1}
        
        try:
            stdin, stdout, stderr = self.ssh.exec_command(
                commande, 
                timeout=10
            )
            output = stdout.read().decode('utf-8')
            erreur = stderr.read().decode('utf-8')
            code = stdout.channel.recv_exit_status()
             
            res :dict ={
                "output": output,
                "erreur": erreur,
                "code": code
            }
            return res
        except Exception as e:
            return {"output": "", "erreur": str(e), "code": 10}
    
    def deconnecter(self):
        self.ssh.close()
        self.connecte = False
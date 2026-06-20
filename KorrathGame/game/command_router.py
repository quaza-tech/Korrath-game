import re
from vm.vm_controller import VMController
from game.fake_command import FakeCommands
from game.Etat_joueur import EtatJoueur

# Commandes qui partent vers la vraie VM
COMMANDES_REELLES = ["ls", "cat", "echo", "cd", "mkdir", "grep", "find", "pwd", "touch", "rm"]

# Commandes fictives gérées par Python
COMMANDES_FICTIVES = ["sudo", "ifconfig", "netstat", "ping", "clear"]

class CommandRouter:
    def __init__(self, vm: VMController):
        self.vm = vm
        self.vm.connecter()
        self.etat = EtatJoueur()
        self.fake = FakeCommands(self.etat)
    
    def router(self, commande: str) -> dict:
        if not commande.strip():
            return {"output": "", "erreur": "no such command", "code": 1}
        
        # Extraire le premier mot de la commande
        first_word : str = commande.split()[0]
        
        # Si premier mot dans COMMANDES_REELLES → envoyer à la VM
        if first_word in COMMANDES_REELLES:
            res = self.vm.executer(commande)
            print(res["output"])
            return res["output"]
        
        # Si premier mot dans COMMANDES_FICTIVES → envoyer à fake_commands
        if first_word in COMMANDES_FICTIVES:
            res = self._executer_fictif(commande)
            return res
        
        # Si inconnu → retourner un dict erreur "commande introuvable"
        return {"output": "", "erreur": "no such command", "code": 1}
    
    def _executer_fictif(self, commande: str) -> dict:
        # Extraire le premier mot et utiliser match/case
        # pour appeler la bonne fonction de simulation
        if re.search("ping",commande):
            res = self.fake.ping(commande.split()[1])
            print(res["output"])
            return res
        
        match commande:
            case "sudo systemctl start vpn":
                res = self.fake.startVPN()
                print(res["output"])
                return res["output"]
            
            case "sudo systemctl stop vpn":
                res = self.fake.stopVPN()
                print(res["output"])
                return res["output"]
            
            case "sudo systemctl status vpn":
                res = self.fake.vpn_status()
                print(res["output"])
                return res["output"]
            
            case "ifconfig":
                res = self.fake.ifconfig()
                print(res)
                return res
            
            case "netstat -an":
                res = self.fake.netstat()
                print(res)
                return res
                
            case "whoami":
                res = self.fake.whoami()
                print(res)
                return res
                
            case "uname -a":
                res = self.fake.uname()
                print(res)
                return res
            case "sudo systemctl status korrath-surveillance":
                res = self.fake.surveillance_status()
                print(res)
                return res
            
            case "clear":
                res = self.fake.clear()
                return res
    
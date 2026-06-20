from game.Etat_joueur import EtatJoueur
import time,re
from datetime import datetime

class FakeCommands:
    def __init__(self, etat: EtatJoueur):
        self._etat = etat
    
    def startVPN(self) -> dict:
        # Si VPN déjà actif → retourner une erreur cohérente
        # Sinon → activer le VPN dans l'état
        # Augmenter légèrement la suspicion
        # Retourner un output immersif qui ressemble à un vrai VPN
        resumer = self._etat.resumer()
        if resumer["VPN"]:
            return {"erreur" : "● vpn.service est déjà actif.", "code" : 1}
        self._etat.change_vpn(True)
        self._etat.change_temps_vpn(time.time())
        
        if resumer["heure"] >= 9.0 and resumer["heure"] <= 19.0:
            self._etat.augmenter_suspicion(0.40)
        
        return {"output" : "[sudo] password for ghost-7: ● vpn.service - Secure Tunnel Service Loaded: loaded (/etc/systemd/system/vpn.service) Active: activating (start)... Résolution DNS...          [OK] Handshake chiffré...       [OK]   Tunnel établi...           [OK] Routage configuré...       [OK] ● Status: CONNECTÉ Nœud  : NL-Amsterdam-03 IP    : masquée","erreur" : "","code" : "0"}
    
    def stopVPN(self) -> dict:
        # Si VPN déjà inactif → retourner une erreur cohérente
        resumer = self._etat.resumer()
        if not resumer["VPN"]:
            return {"erreur" : "● vpn.service est déjà inactif.", "code" : 1}
        
        self._etat.change_vpn(False)
        # Sinon → désactiver le VPN dans l'état
        # Retourner un output immersif
        return {"output" :f"● vpn.service - Arrêt en cours...\n Fermeture du tunnel...  [OK]\n Restauration DNS...     [OK]\n Durée de session : {time.time()-self._etat.resumer()["temps session vpn"]} minutes \n● Status: DÉCONNECTÉ","erreur" : None,"code" : 0}
    
    def statusVPN(self) -> dict:
        # Retourner l'état actuel du VPN de façon immersive
        # Afficher la jauge de suspicion ? Ou la cacher ?
        temps = self._etat.resumer()["temps session vpn"]-time.time()
        if self._etat.resumer()["VPN"]:
            return {"output" :f"● vpn.service - Secure Tunnel Service\n Active : active (running) depuis {temps} min\n Nœud   : NL-Amsterdam-03\n Statut : CONNECTÉ ✅","erreur" : None,"code" : 0}
        else:
            return {"output" :"● vpn.service \nActive : inactive (dead) \nStatut : DÉCONNECTÉ","erreur" : None,"code" : 0}
        
    
    def ping(self, adresse: str) -> dict:
        # Retourner un faux ping immersif
        # Si adresse == "resistance.net" → output spécial narratif
        # Sinon → faux ping générique
        if not self._etat.resumer()["VPN"] and re.search("resistance.net",adresse):
            return {"output" :"ping: resistance.net: \nNom ou service inconnu [Connexion refusée — VPN requis]","erreur" : None,"code" : 0}
        else :
            return {"output" :"PING resistance.net (185.220.101.47)\n 64 bytes from 185.220.101.47: icmp_seq=1 ttl=64 time=47.3 ms \n64 bytes from 185.220.101.47: icmp_seq=2 ttl=64 time=44.1 ms \n64 bytes from 185.220.101.47: icmp_seq=3 ttl=64 time=45.8 ms \n--- résumé : 3 transmis, 3 reçus, 0% perte","erreur" : None,"code" : 0}
        
    def uname(self) -> str:
        return "Linux korrath-ws-447 5.15.0-korrath #1 SMP x86_64 GNU/Linux"

    def surveillance_status(self) -> str:
        # Toujours actif, toujours flippant
        h = datetime.now().hour
        return f"""● korrath-surveillance.service
   Active  : active (running) depuis le boot
   Modules : réseau, frappe, processus
   Rapport : transmis à VEIL — {h:02d}:00
   
[Ce service ne peut pas être arrêté]"""

    def ifconfig(self) -> str:
        if self.state.vpn_actif:
            return """eth0  Link encap:Ethernet \ninet addr:192.168.1.47
      \ntun0  Link encap:UNSPEC  ← tunnel VPN actif
      \ninet addr:10.8.0.6
      \nP-t-P:10.8.0.1"""
        else:
            return """eth0  Link encap:Ethernet
      \ninet addr:192.168.1.47
      
\n[Aucun tunnel VPN actif]"""
    
    def netstat(self) -> str:
        base = """Connexions Internet actives :\n
Proto  Adresse locale      Adresse distante    État\n
tcp    127.0.0.1:5432      0.0.0.0:*           LISTEN\n
tcp    0.0.0.0:22          0.0.0.0:*           LISTEN\n"""
        
        if self.state.vpn_actif:
            base += """
tcp    10.8.0.6:58432      nl-amsterdam:1194   ESTABLISHED ← VPN"""
        
        return base
    def whoami(self) -> str:
        return "ghost-7"
    
    def clear(self) -> str:
        return "\x1b[2J\x1b[H" 
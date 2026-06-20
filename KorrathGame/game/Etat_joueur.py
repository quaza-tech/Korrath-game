import time

class EtatJoueur:
    def __init__(self):
        self._Etat_VPN : bool = False
        self._temps_vpn : float = 0.0
        self._jauge_suspicion : float = 0.0
        self._jour : int = 1
        self._heure : float = 8.0
        self._acte : int = 1
        self._mission : str = ""
    
    def change_temps_vpn(self,time : time):
        self._temps_vpn = time
    
    def est_heure_travail(self) -> bool:
        return True if self.heure >= 8.00 and self.heure <= 19.0 else False
    def change_vpn(self,action  : bool):
        self._Etat_VPN = action 
         
    def augmenter_suspicion(self,valeur : float):
        self._jauge_suspicion = min(100, self._jauge_suspicion + valeur)
    
    def diminution_suspicion(self, valeur : float):
        self._jauge_suspicion = max(0, self._jauge_suspicion - valeur)
        
    def resumer(self) -> dict:
        return {"VPN" : self._Etat_VPN,"Suspicion" : self._jauge_suspicion,"Jour" : self._jour, "heure" : self._heure, "acte" : self._acte, "mission actuel" : self._mission,"temps session vpn" : self._temps_vpn}
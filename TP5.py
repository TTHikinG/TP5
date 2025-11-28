import math
from abc import ABC, abstractmethod
import re

# EXERCICES 1 & 2 : Hiérarchie d'Exceptions
# EXERCICE 1: Exceptions Bancaires 
class SoldeInsuffisantException(Exception):
    """Exception levée quand le solde est inférieur au montant du retrait."""
    pass

class MontantNegatifException(Exception):
    """Extension: Exception levée pour les montants non positifs."""
    pass

# EXERCICE 2: Hiérarchie de Réservation 
class ReservationException(Exception):
    """Classe de base pour toutes les erreurs de réservation."""
    pass

class CapaciteDepasseeException(ReservationException): 
    """Levée si le nombre de places demandées dépasse la capacité restante."""
    pass
    
class NombreInvalideException(ReservationException): 
    """Levée si le nombre de places demandé est <= 0."""
    pass
    
class NomClientInvalideException(ReservationException): 
    """Levée si le nom du client est vide."""
    pass
# CLASSES MÉTIER
#EXERCICE 1 : Compte Bancaire 
class CompteBancaire:
    def __init__(self, nom: str, solde: float = 0):
        self.nom = nom
        self.solde = solde

    def deposer(self, montant: float):
        if montant <= 0:
            raise MontantNegatifException("Le montant du dépôt doit être strictement positif.")
        self.solde += montant

    def retirer(self, montant: float):
        if montant <= 0:
            raise MontantNegatifException("Le montant du retrait doit être strictement positif.")
            
        if montant > self.solde:
            raise SoldeInsuffisantException("Solde insuffisant pour ce retrait.")
            
        self.solde -= montant

    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde:.2f}€")

# EXERCICE 2 : Système d'Événement 
class Evenement:
    def __init__(self, nom: str, capacite: int):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0

    def reserver(self, nom_client: str, nb_places: int):
        if not nom_client or not nom_client.strip():
            raise NomClientInvalideException("Nom du client requis.")
            
        if nb_places <= 0:
            raise NombreInvalideException("Nombre de places invalide (doit être > 0).")
            
        if self.places_reservees + nb_places > self.capacite:
            raise CapaciteDepasseeException(
                f"Capacité dépassée. Il ne reste que {self.capacite - self.places_reservees} places."
            )

        self.places_reservees += nb_places
        print(f"Réservation confirmée pour {nom_client} ({nb_places} places).")

    def afficher(self):
        print(f"Événement: {self.nom} — {self.places_reservees}/{self.capacite} places réservées")
# EXERCICE 3 : Import CSV (Architecture d'Exceptions pour le TP)
# (Les fonctions ne sont pas implémentées ici, conformément à la consigne du TP)

class CsvException(Exception):
    """Classe de base pour toutes les erreurs spécifiques à l'import CSV."""
    pass

class FichierIntrouvableException(CsvException): 
    """Levée si le fichier CSV n'existe pas."""
    pass

class LigneInvalideException(CsvException): 
    """Levée si une ligne n'a pas le bon format."""
    pass

class PrixNegatifException(CsvException): 
    """Levée si le prix est invalide ou négatif."""
    pass

# Fonction utilitaire non implémentée (à compléter par l'utilisateur)
def charger_csv(chemin: str):
    raise NotImplementedError("La fonction charger_csv n'est pas implémentée dans ce document.")
# EXÉCUTION DES DÉMONSTRATION

if __name__ == "__main__":
    
    print("=============================================")
    print("DÉMONSTRATION EXERCICE 1 : COMPTE BANCAIRE")
    print("=============================================")
    compte = CompteBancaire("Alice", 100.00)
    compte.afficher()
    
    try:
        print("\nTentative de retrait de 150€ (Échec attendu: Solde insuffisant)...")
        compte.retirer(150.00)
    except SoldeInsuffisantException as e:
        print(f"Erreur capturée: {e.__class__.__name__} - {e}")
    
    try:
        print("\nTentative de dépôt de -20€ (Échec attendu: Montant négatif)...")
        compte.deposer(-20.00)
    except MontantNegatifException as e:
        print(f"Erreur capturée: {e.__class__.__name__} - {e}")
        
    try:
        print("\nTentative de retrait de 30€ (Succès)...")
        compte.retirer(30.00)
        compte.afficher()
    except Exception as e:
        print(f"Erreur inattendue: {e}")
    
    print("\n" + "="*45)
    print("DÉMONSTRATION EXERCICE 2 : SYSTÈME DE RÉSERVATION")
    print("=============================================")
    event = Evenement("Concert de Jazz", 5)
    event.afficher()
    
    try:
        # Test Nom Client Invalide
        print("\nTest 1 : Réservation nom vide...")
        event.reserver(" ", 2)
    except NomClientInvalideException as e:
        print(f"Erreur capturée: {e.__class__.__name__} - {e}")
        
    try:
        # Test Réservation réussie
        print("\nTest 2 : Réservation 3 places (Succès)...")
        event.reserver("Charlie", 3)
        event.afficher()

        # Test Capacité Dépassée
        print("\nTest 3 : Réservation 3 places (Capacité dépassée)...")
        event.reserver("David", 3)
    except CapaciteDepasseeException as e:
        print(f"Erreur capturée: {e.__class__.__name__} - {e}")

    print("\n" + "="*45)
    
    print("DÉMONSTRATION EXERCICE 3 : IMPORT CSV (Architecture)")
    print("=============================================")
    try:
        # Cet appel échouera avec NotImplementedError car la fonction n'est pas codée
        charger_csv("test_file.csv")
    except NotImplementedError as e:
        print(f"Architecture des exceptions en place. La fonction {e} doit être implémentée.")
    except Exception as e:
        print(f"Erreur inattendue capturée: {e}")
        
    print("=============================================")
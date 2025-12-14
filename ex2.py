from datetime import datetime
from contextlib import ExitStack

# Partie 1 - ConnectionManager
class ConnectionManager:
    def __init__(self, service_name):
        self.service_name = service_name

    def __enter__(self):
        print(f"[{datetime.now()}] Connexion à {self.service_name} établie.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"[{datetime.now()}] Déconnexion de {self.service_name}.")
        if exc_type:
            print(f"Erreur détectée : {exc_type.__name__} — {exc_value}")

# Tests
if __name__ == "__main__":
    print("=== Test Partie 1 ===")
    with ConnectionManager("Serveur A") as conn:
        print(f"Utilisation de {conn.service_name}")
    
    print("\n=== Test Partie 2 ===")
    with ExitStack() as stack:
        log = stack.enter_context(open("log.txt", "a"))
        conn = stack.enter_context(ConnectionManager("Serveur X"))
        log.write(f"[{datetime.now()}] Tâche effectuée sur {conn.service_name}\n")
    
    print("\n=== Test Partie 3 (avec erreur) ===")
    try:
        with ExitStack() as stack:
            log = stack.enter_context(open("log.txt", "a"))
            conn = stack.enter_context(ConnectionManager("Base Y"))
            raise RuntimeError("Erreur de traitement")
    except RuntimeError:
        print("Exception attrapée après nettoyage des ressources")
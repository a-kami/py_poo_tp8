import csv
from datetime import datetime
from contextlib import ExitStack

class BatchProcessor:
    def __init__(self, input_file, log_file="journal.log"):
        self.input_file = input_file
        self.log_file = log_file
        self.input_handle = None
        self.log_handle = None
        
    def __enter__(self):
        # Ouvrir les deux fichiers
        self.input_handle = open(self.input_file, 'r', newline='')
        self.log_handle = open(self.log_file, 'a')
        
        # Journaliser le début du traitement
        self._log(f"Début du traitement du fichier {self.input_file}")
        
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Journaliser la fin du traitement
        status = "avec erreur" if exc_type else "avec succès"
        self._log(f"Fin du traitement {status}")
        
        # Fermer les fichiers
        if self.input_handle:
            self.input_handle.close()
        if self.log_handle:
            self.log_handle.close()
        
        # Si une erreur s'est produite, on la propage
        return False  # Ne pas supprimer l'exception
    
    def _log(self, message):
        """Écrire un message dans le journal avec timestamp"""
        if self.log_handle:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.log_handle.write(f"[{timestamp}] {message}\n")
            self.log_handle.flush()
    
    def process(self):
        """Traiter toutes les lignes du CSV"""
        reader = csv.reader(self.input_handle)
        for i, row in enumerate(reader, 1):
            try:
                # Simuler un traitement
                self._log(f"Traitement ligne {i}: {row}")
                print(f"Traitement: {row}")
            except Exception as e:
                self._log(f"ERREUR ligne {i}: {e}")
                raise  # Propager l'erreur


# Version alternative avec ExitStack (plus élégante)
def batch_process(input_file, log_file="journal.log"):
    """Version utilisant ExitStack pour une gestion plus propre"""
    with ExitStack() as stack:
        # Ouvrir les fichiers
        input_handle = stack.enter_context(open(input_file, 'r', newline=''))
        log_handle = stack.enter_context(open(log_file, 'a'))
        
        # Fonction de journalisation
        def log(message):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_handle.write(f"[{timestamp}] {message}\n")
            log_handle.flush()
        
        # Début du traitement
        log(f"Début du traitement du fichier {input_file}")
        
        try:
            # Traitement des lignes
            reader = csv.reader(input_handle)
            for i, row in enumerate(reader, 1):
                log(f"Traitement ligne {i}: {row}")
                print(f"Traitement: {row}")
                
                # Simulation d'erreur optionnelle
                # if i == 3:
                #     raise ValueError("Erreur simulée")
                    
        except Exception as e:
            log(f"ERREUR: {e}")
            raise
        finally:
            log(f"Fin du traitement")


# Test
if __name__ == "__main__":
    # Créer un fichier CSV de test
    test_data = [
        ["operation1", "param1", "value1"],
        ["operation2", "param2", "value2"],
        ["operation3", "param3", "value3"]
    ]
    
    with open("operations.csv", "w", newline='') as f:
        writer = csv.writer(f)
        writer.writerows(test_data)
    
    print("=== Test avec la classe BatchProcessor ===")
    try:
        with BatchProcessor("operations.csv") as processor:
            processor.process()
    except Exception as e:
        print(f"Erreur capturée: {e}")
    
    print("\n=== Test avec la fonction batch_process ===")
    try:
        batch_process("operations.csv")
    except Exception as e:
        print(f"Erreur capturée: {e}")
    
    # Afficher le journal
    print("\n=== Contenu du journal ===")
    with open("journal.log", "r") as f:
        print(f.read())
from pathlib import Path
from contextlib import contextmanager, ExitStack

# Partie 1 - Classe avec __enter__ et __exit__
class TempFileWriter:
    def __enter__(self):
        self.filepath = Path("temp.txt")
        self.f = self.filepath.open("w")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.f.close()
        self.filepath.unlink()

# Partie 2 - Décorateur contextmanager
@contextmanager
def temp_file():
    path = Path("temp.txt")
    f = path.open("w")
    try:
        yield f
    finally:
        f.close()
        path.unlink()

# Partie 3 - Gestion multiple avec ExitStack
def multiple_files():
    paths = ["a.txt", "b.txt", "c.txt"]
    with ExitStack() as stack:
        files = [stack.enter_context(open(p, "w")) for p in paths]
        for f in files:
            f.write("test\n")

# Tests
if __name__ == "__main__":
    # Test Partie 1
    with TempFileWriter() as f:
        f.write("Contenu temporaire\n")
    
    # Test Partie 2  
    with temp_file() as f:
        f.write("Autre test\n")
    
    # Test Partie 3
    multiple_files()
    print("Tous les tests sont terminés !")
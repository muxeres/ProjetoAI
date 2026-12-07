from datetime import date
import difflib
import hashlib

class RegistroDePrompt:
    #Historial INPUTABLE de promtps. Para auditar a versión que me generó cada respuesta

    def __init__(self):
        self.versiones = []

    def registrar(self,nombre,texto,autor,nota):
        version = {
            "nombre": nombre,
            "huella": generar_huella(texto),
            "texto": texto,
            "autor": autor,
            "fecha": str(date.today()),
            "nota": nota,
            "hash": hashlib.sha256(texto.encode()).hexdigest()
        }
        self.versiones.append(version)
        return version
    
    def ultim(self,nombre):
        candidates = [v for v in self.versiones if v["nombre"] == nombre]
        return candidates[-1] if candidates else None
    
def diff_prompts(anterior, nueva):
    #Compara dos prompts y devuelve un resumen de las diferencias
    palabras_anteriores = anterior.split()
    palabras_nuevas = nueva.split()

    return list(
        difflib.unified_diff(
            palabras_anteriores, 
            palabras_nuevas, 
            fromfile='version_anterior',
            tofile='version_nueva',
            lineterm=''
        ))
    

    def generar_huella(texto):
        #Genera una huella digital del prompt para identificarlo de manera única
        return hashlib.sha256(texto.encode()).hexdigest()
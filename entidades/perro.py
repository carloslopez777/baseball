from exceptions.perro_error import PerroError
from exceptions.edad_perro_error import EdadPerroError

class Perro:
    
    def __init__(self, nombre: str, color: str, onomatopeya: str, edad: int):
        self.nombre = nombre
        self.color = color
        self.onomatopeya = onomatopeya
        self.edad = edad
        
    def saludar(self) -> str:
        if self.onomatopeya != "guau":
            raise PerroError("Este perro está haciendo un sonido muy raro, no parece perro...")
        if self.edad > 20:
            raise EdadPerroError("Este perro está muy viejo para ser perro...")
        return f"Hola, {self.nombre}, mucho gusto, tengo {self.edad} años."
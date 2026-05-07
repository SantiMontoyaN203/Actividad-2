class Persona:
    def __init__(self, nombre: str, apellido: str, documento: str, fecha_nacimiento: int, pais: str, genero: str):
        self.nombre = nombre
        self.apellido = apellido
        self.documento = documento
        self.fecha_nacimiento = fecha_nacimiento
        self.pais = pais
        self.genero = genero

    def imprimir_datos(self):
        print(f"\nDatos de la Persona:")
        print(f"Nombre: {self.nombre}")
        print(f"Apellido: {self.apellido}")
        print(f"Documento: {self.documento}")
        print(f"Año de Nacimiento: {self.fecha_nacimiento}")
        print(f"País: {self.pais}")
        print(f"Género: {self.genero}")

if __name__ == "__main__":
    personas = []
    
    for i in range(1, 3):
        print(f"--- Registro de la Persona {i} ---")
        nom = input("Ingrese el nombre: ")
        ape = input("Ingrese el apellido: ")
        doc = input("Ingrese el número de documento: ")
        fecha = int(input("Ingrese el año de nacimiento: "))
        pais = input("Ingrese el país: ")
        genero = input("Ingrese el género (M/F): ").upper()
        
        nueva_persona = Persona(nom, ape, doc, fecha, pais, genero)
        personas.append(nueva_persona)

    for p in personas:
        p.imprimir_datos()
class Planeta:
    def __init__(self, nombre: str | None = None, satelites: int = 0, masa: float = 0.0, volumen: float = 0.0, diametro: int = 0, distancia_sol: int = 0, tipo: str = "TERRESTRE", observable: bool = False, orbital: int = 0, rotacional: int = 0):
        self.nombre = nombre
        self.satelites = satelites
        self.masa = masa
        self.volumen = volumen
        self.diametro = diametro
        self.distancia_sol = distancia_sol
        self.tipo = tipo
        self.observable = observable
        self.orbital = orbital
        self.rotacional = rotacional

    def imprimir_datos(self):
        print(f"\n--- Información del Planeta: {self.nombre} ---")
        print(f"Satélites: {self.satelites}")
        print(f"Masa: {self.masa} kg")
        print(f"Volumen: {self.volumen} km3")
        print(f"Diámetro: {self.diametro} km")
        print(f"Distancia media al Sol: {self.distancia_sol} millones de km")
        print(f"Tipo de planeta: {self.tipo}")
        print(f"Observable a simple vista: {'Sí' if self.observable else 'No'}")
        print(f"Periodo orbital: {self.orbital} años")
        print(f"Periodo rotacional: {self.rotacional} días")

    def calcular_densidad(self) -> float:
        if self.volumen == 0:
            return 0.0
        return self.masa / self.volumen

    def planeta_exterior(self) -> bool:
        distancia_en_km = self.distancia_sol * 1_000_000
        un_astronomica_km = 149597870
        distancia_ua = distancia_en_km / un_astronomica_km
        return distancia_ua > 3.4

if __name__ == "__main__":
    planetas = []
    
    for i in range(1, 3):
        print(f"\nIngrese los datos para el Planeta {i}:")
        n = input("Nombre: ")
        s = int(input("Cantidad de satélites: "))
        m = float(input("Masa (en kg): "))
        v = float(input("Volumen (en km3): "))
        d = int(input("Diámetro (en km): "))
        dist = int(input("Distancia al Sol (millones de km): "))
        t = input("Tipo (GASEOSO, TERRESTRE, ENANO): ").upper()
        obs = input("¿Es observable a simple vista? (s/n): ").lower() == 's'
        orb = int(input("Periodo orbital (en años): "))
        rot = int(input("Periodo rotacional (en días): "))
        
        p = Planeta(n, s, m, v, d, dist, t, obs, orb, rot)
        planetas.append(p)

    for p in planetas:
        p.imprimir_datos()
        print(f"Densidad calculada: {p.calcular_densidad()} kg/km3")
        print(f"¿Es un planeta exterior?: {'SÍ' if p.planeta_exterior() else 'NO'}")
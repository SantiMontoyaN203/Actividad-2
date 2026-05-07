class Automovil:
    def __init__(self, marca: str, modelo: int, motor: float, combustible: str, tipo: str, puertas: int, asientos: int, v_max: int, color: str, es_automatico: bool):
        self._marca = marca
        self._modelo = modelo
        self._motor = motor
        self._combustible = combustible
        self._tipo = tipo
        self._puertas = puertas
        self._asientos = asientos
        self._v_max = v_max
        self._color = color
        self._es_automatico = es_automatico
        self._v_actual = 0
        self._total_multas = 0

    def get_v_actual(self): return self._v_actual

    def set_v_actual(self, nueva_v: int):
        if nueva_v < 0:
            print("Alerta: La velocidad no puede ser negativa.")
            self._v_actual = 0
        elif nueva_v > self._v_max:
            self._generar_multa()
            self._v_actual = self._v_max
        else:
            self._v_actual = nueva_v

    def get_es_automatico(self): return self._es_automatico
    def set_es_automatico(self, valor: bool): self._es_automatico = valor

    def _generar_multa(self):
        valor_incidente = 200000
        self._total_multas += valor_incidente
        print(f"\n[!] MULTA GENERADA por intentar superar los {self._v_max} km/h.")
        print(f"    Valor multa: ${valor_incidente} | Total acumulado: ${self._total_multas}")

    def tiene_multas(self): return self._total_multas > 0
    def get_total_multas(self): return self._total_multas

    def acelerar(self, incremento: int):
        self.set_v_actual(self._v_actual + incremento)
        print(f"Velocidad tras acelerar: {self._v_actual} km/h")

    def desacelerar(self, decremento: int):
        self.set_v_actual(self._v_actual - decremento)
        print(f"Velocidad tras desacelerar: {self._v_actual} km/h")

    def frenar(self):
        self._v_actual = 0
        print("Vehículo frenado (0 km/h).")

    def calcular_tiempo_llegada(self, distancia: float):
        if self._v_actual == 0: return float('inf')
        return distancia / self._v_actual

    def mostrar_datos(self):
        print(f"\n--- INFORMACIÓN GENERAL ---")
        print(f"Marca: {self._marca} | Modelo: {self._modelo} | Color: {self._color}")
        print(f"Motor: {self._motor}L | Combustible: {self._combustible}")
        print(f"Transmisión: {'Automático' if self._es_automatico else 'Manual'}")
        print(f"Multas acumuladas: ${self._total_multas}")

if __name__ == "__main__":
    print(">>> FORMULARIO DE REGISTRO DE VEHÍCULO <<<")
    m = input("Ingrese Marca: ")
    mo = int(input("Ingrese Año (Modelo): "))
    mot = float(input("Ingrese Cilindraje del motor (L): "))
    com = input("Tipo de Combustible (Gasolina/Diesel/etc.): ")
    tip = input("Tipo de Automóvil (Sedán/SUV/etc.): ")
    pue = int(input("Número de puertas: "))
    asi = int(input("Número de asientos: "))
    vmx = int(input("Velocidad máxima permitida (km/h): "))
    col = input("Color del vehículo: ")
    aut = input("¿Es automático? (S/N): ").upper() == 'S'

    mi_auto = Automovil(m, mo, mot, com, tip, pue, asi, vmx, col, aut)
    mi_auto.mostrar_datos()

    print("\n>>> INICIANDO PRUEBAS DE CONDUCCIÓN <<<")
    
    print("\nEstableciendo velocidad a 100 km/h...")
    mi_auto.set_v_actual(100)
    
    mi_auto.acelerar(20)
    
    mi_auto.desacelerar(50)
    
    print(f"\nIntentando acelerar a {vmx + 50} km/h para probar multas...")
    mi_auto.set_v_actual(vmx + 50)
    
    mi_auto.frenar()

    print(f"\nResumen final de infracciones:")
    print(f"¿Tiene multas?: {'SÍ' if mi_auto.tiene_multas() else 'NO'}")
    print(f"Valor total a pagar: ${mi_auto.get_total_multas()}")
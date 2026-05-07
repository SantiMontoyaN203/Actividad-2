class CuentaBancaria:
    def __init__(self, nombres: str, apellidos: str, numero_cuenta: int, tipo_cuenta: str, interes_mensual: float):
        self._nombres = nombres
        self._apellidos = apellidos
        self._numero_cuenta = numero_cuenta
        self._tipo_cuenta = tipo_cuenta
        self._interes_mensual = interes_mensual
        self._saldo = 0.0

    def imprimir_datos(self):
        print(f"\n--- Datos de la Cuenta ---")
        print(f"Titular: {self._nombres} {self._apellidos}")
        print(f"Número: {self._numero_cuenta}")
        print(f"Tipo: {self._tipo_cuenta}")
        print(f"Saldo actual: ${self._saldo:,.2f}")
        print(f"Tasa de interés: {self._interes_mensual}%")

    def consultar_saldo(self):
        print(f"El saldo actual es: ${self._saldo:,.2f}")
        return self._saldo

    def consignar(self, valor: float):
        if valor > 0:
            self._saldo += valor
            print(f"Consignación exitosa. Nuevo saldo: ${self._saldo:,.2f}")
        else:
            print("El valor a consignar debe ser positivo.")

    def retirar(self, valor: float):
        if valor <= self._saldo:
            self._saldo -= valor
            print(f"Retiro exitoso. Nuevo saldo: ${self._saldo:,.2f}")
        else:
            print(f"Error: Saldo insuficiente. Intento de retiro: ${valor} | Saldo: ${self._saldo}")

    def aplicar_interes_mensual(self):
        interes_calculado = self._saldo * (self._interes_mensual / 100)
        self._saldo += interes_calculado
        print(f"Interés aplicado: ${interes_calculado:,.2f}. Nuevo saldo: ${self._saldo:,.2f}")

if __name__ == "__main__":
    print("=== REGISTRO DE NUEVA CUENTA BANCARIA ===")
    nom = input("Nombres del titular: ")
    ape = input("Apellidos del titular: ")
    num = int(input("Número de cuenta: "))
    tipo = input("Tipo de cuenta (Ahorros/Corriente): ")
    tasa = float(input("Porcentaje de interés mensual: "))
    mi_cuenta = CuentaBancaria(nom, ape, num, tipo, tasa)

    while True:
        print("\n1. Consultar datos | 2. Consignar | 3. Retirar | 4. Aplicar Interés | 5. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mi_cuenta.imprimir_datos()
        elif opcion == "2":
            v = float(input("Valor a consignar: "))
            mi_cuenta.consignar(v)
        elif opcion == "3":
            v = float(input("Valor a retirar: "))
            mi_cuenta.retirar(v)
        elif opcion == "4":
            mi_cuenta.aplicar_interes_mensual()
        elif opcion == "5":
            print("Gracias por usar nuestro sistema bancario.")
            break
        else:
            print("Opción no válida.")
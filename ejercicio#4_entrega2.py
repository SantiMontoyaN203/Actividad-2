import math

class Circulo:
    def __init__(self, radio: float):
        self._radio = radio

    def calcular_area(self) -> float:
        return math.pi * (self._radio ** 2)

    def calcular_perimetro(self) -> float:
        return 2 * math.pi * self._radio

class Rectangulo:
    def __init__(self, base: float, altura: float):
        self._base = base
        self._altura = altura

    def calcular_area(self) -> float:
        return self._base * self._altura

    def calcular_perimetro(self) -> float:
        return 2 * (self._base + self._altura)

class Cuadrado:
    def __init__(self, lado: float):
        self._lado = lado

    def calcular_area(self) -> float:
        return self._lado ** 2

    def calcular_perimetro(self) -> float:
        return 4 * self._lado

class Triangulo:
    def __init__(self, base: float, altura: float):
        self._base = base
        self._altura = altura

    def calcular_area(self) -> float:
        return (self._base * self._altura) / 2

    def calcular_perimetro(self) -> float:
        return self._base + self._altura + self.calcular_hipotenusa()

    def calcular_hipotenusa(self) -> float:
        return math.sqrt((self._base ** 2) + (self._altura ** 2))
    
    def determinar_tipo_triangulo(self) -> str:
        h = self.calcular_hipotenusa()
        b = self._base
        a = self._altura
        
        # Lógica de clasificación
        if b == a == h:
            return "Equilátero"
        elif b != a and b != h and a != h:
            return "Escaleno"
        else:
            return "Isósceles"

class Rombo:
    def __init__(self, d_mayor: float, d_menor: float, lado: float):
        self._d_mayor = d_mayor
        self._d_menor = d_menor
        self._lado = lado

    def calcular_area(self) -> float:
        return (self._d_mayor * self._d_menor) / 2

    def calcular_perimetro(self) -> float:
        return 4 * self._lado

class Trapecio:
    def __init__(self, b_mayor: float, b_menor: float, altura: float, l1: float, l2: float):
        self._b_mayor = b_mayor
        self._b_menor = b_menor
        self._altura = altura
        self._l1 = l1
        self._l2 = l2

    def calcular_area(self) -> float:
        return ((self._b_mayor + self._b_menor) * self._altura) / 2

    def calcular_perimetro(self) -> float:
        return self._b_mayor + self._b_menor + self._l1 + self._l2

if __name__ == "__main__":
    print("--- CÁLCULO DE FIGURAS GEOMÉTRICAS ---")

    r = float(input("\nCírculo - Ingrese el radio (cm): "))
    fig_circulo = Circulo(r)
    print(f"Área: {fig_circulo.calcular_area():.2f} | Perímetro: {fig_circulo.calcular_perimetro():.2f}")

    br = float(input("\nRectángulo - Ingrese la base (cm): "))
    ar = float(input("Rectángulo - Ingrese la altura (cm): "))
    fig_rectangulo = Rectangulo(br, ar)
    print(f"Área: {fig_rectangulo.calcular_area()} | Perímetro: {fig_rectangulo.calcular_perimetro()}")

    lc = float(input("\nCuadrado - Ingrese la longitud del lado (cm): "))
    fig_cuadrado = Cuadrado(lc)
    print(f"Área: {fig_cuadrado.calcular_area()} | Perímetro: {fig_cuadrado.calcular_perimetro()}")

    bt = float(input("\nTriángulo Rectángulo - Ingrese la base (cm): "))
    at = float(input("Triángulo Rectángulo - Ingrese la altura (cm): "))
    fig_triangulo = Triangulo(bt, at)
    print(f"Hipotenusa: {fig_triangulo.calcular_hipotenusa():.2f}")
    print(f"Área: {fig_triangulo.calcular_area()} | Perímetro: {fig_triangulo.calcular_perimetro():.2f}")
    print(f"Tipo de triángulo: {fig_triangulo.determinar_tipo_triangulo()}")

    dm = float(input("\nRombo - Ingrese diagonal mayor (cm): "))
    dn = float(input("Rombo - Ingrese diagonal menor (cm): "))
    lr = float(input("Rombo - Ingrese la longitud del lado (cm): "))
    fig_rombo = Rombo(dm, dn, lr)
    print(f"Área: {fig_rombo.calcular_area()} | Perímetro: {fig_rombo.calcular_perimetro()}")

    bm = float(input("\nTrapecio - Ingrese base mayor (cm): "))
    bn = float(input("Trapecio - Ingrese base menor (cm): "))
    ht = float(input("Trapecio - Ingrese la altura (cm): "))
    l1 = float(input("Trapecio - Ingrese el lado 1 (cm): "))
    l2 = float(input("Trapecio - Ingrese el lado 2 (cm): "))
    fig_trapecio = Trapecio(bm, bn, ht, l1, l2)
    print(f"Área: {fig_trapecio.calcular_area()} | Perímetro: {fig_trapecio.calcular_perimetro()}")
from figura_geometrica import FiguraGeometrica

class Cuadrado(FiguraGeometrica):
    """
    Clase que representa un cuadrado.
    Hereda de FiguraGeometrica y asegura que ancho y alto sean iguales.
    """
    def __init__(self, lado: float):
        """
        Constructor del Cuadrado.

        Args:
            lado (float): Longitud del lado del cuadrado

        Raises:
            ValueError: Si el lado no es mayor que 0
        """
        # Llamar al constructor padre con lado para ambas dimensiones
        super().__init__(lado, lado)
        self._lado = lado

    @property
    def lado(self):
        """Obtiene el lado del cuadrado"""
        return self._lado

    @lado.setter
    def lado(self, valor):
        """
        Establece el lado del cuadrado y actualiza ancho y alto.

        Args:
            valor (float): Nuevo valor del lado

        Raises:
            ValueError: Si el valor no es mayor que 0
        """
        if valor <= 0:
            raise ValueError(f'El lado debe ser mayor que 0. Valor recibido: {valor}')
        self._lado = valor
        self._ancho = valor
        self._alto = valor

    def area(self):
        """
        Calcula el área del cuadrado.

        Returns:
            float: Área del cuadrado (lado * lado)
        """
        return self._lado ** 2

    def perimetro(self):
        """
        Calcula el perímetro del cuadrado.

        Returns:
            float: Perímetro del cuadrado (4 * lado)
        """
        return 4 * self._lado

    def __str__(self):
        """
        Representación en string del cuadrado.

        Returns:
            str: Descripción del cuadrado
        """
        return f'Cuadrado [lado={self._lado}]'


if __name__ == '__main__':
    # Pruebas de la clase Cuadrado
    print('=== Prueba Cuadrado ===')
    cuadrado1 = Cuadrado(5)
    print(cuadrado1)
    print(f'Área: {cuadrado1.area()}')
    print(f'Perímetro: {cuadrado1.perimetro()}')

    # Modificar lado
    cuadrado1.lado = 10
    print(f'\nDespués de modificar lado a 10:')
    print(cuadrado1)
    print(f'Área: {cuadrado1.area()}')
    print(f'Perímetro: {cuadrado1.perimetro()}')

    # Prueba de validación
    try:
        cuadrado2 = Cuadrado(-3)
    except ValueError as e:
        print(f'\nError capturado: {e}')
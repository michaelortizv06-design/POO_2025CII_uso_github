from figura_geometrica import FiguraGeometrica

class Rectangulo(FiguraGeometrica):
    """
    Clase que representa un rectángulo.
    Hereda de FiguraGeometrica.
    """
    def __init__(self, ancho: float, alto: float):
        """
        Constructor del Rectángulo.

        Args:
            ancho (float): Ancho del rectángulo
            alto (float): Alto del rectángulo

        Raises:
            ValueError: Si ancho o alto no son mayores que 0
        """
        # Llamar al constructor padre
        super().__init__(ancho, alto)

    def area(self):
        """
        Calcula el área del rectángulo.

        Returns:
            float: Área del rectángulo (ancho * alto)
        """
        return self._ancho * self._alto

    def perimetro(self):
        """
        Calcula el perímetro del rectángulo.

        Returns:
            float: Perímetro del rectángulo (2 * ancho + 2 * alto)
        """
        return 2 * (self._ancho + self._alto)

    def __str__(self):
        """
        Representación en string del rectángulo.

        Returns:
            str: Descripción del rectángulo
        """
        return f'Rectangulo [ancho={self._ancho}, alto={self._alto}]'


if __name__ == '__main__':
    # Pruebas de la clase Rectangulo
    print('=== Prueba Rectangulo ===')
    rectangulo1 = Rectangulo(10, 5)
    print(rectangulo1)
    print(f'Área: {rectangulo1.area()}')
    print(f'Perímetro: {rectangulo1.perimetro()}')

    # Modificar dimensiones
    rectangulo1.ancho = 15
    rectangulo1.alto = 8
    print(f'\nDespués de modificar dimensiones:')
    print(rectangulo1)
    print(f'Área: {rectangulo1.area()}')
    print(f'Perímetro: {rectangulo1.perimetro()}')

    # Prueba de validación
    try:
        rectangulo2 = Rectangulo(5, 0)
    except ValueError as e:
        print(f'\nError capturado: {e}')
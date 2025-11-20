class FiguraGeometrica:
    """
    Clase base para representar figuras geométricas con alto y ancho.
    Implementa encapsulamiento y validaciones básicas.
    """
    def __init__(self, ancho: float, alto: float):
        """
        Constructor de FiguraGeometrica.

        Args:
            ancho (float): Ancho de la figura
            alto (float): Alto de la figura

        Raises:
            ValueError: Si ancho o alto no son mayores que 0
        """
        self._ancho = None
        self._alto = None
        self.ancho = ancho  # Usa el setter para validación
        self.alto = alto  # Usa el setter para validación

    @property
    def ancho(self):
        """Obtiene el ancho de la figura"""
        return self._ancho

    @ancho.setter
    def ancho(self, valor):
        """
        Establece el ancho de la figura con validación.

        Args:
            valor (float): Nuevo valor de ancho

        Raises:
            ValueError: Si el valor no es mayor que 0
        """
        if valor <= 0:
            raise ValueError(f'El ancho debe ser mayor que 0. Valor recibido: {valor}')
        self._ancho = valor

    @property
    def alto(self):
        """Obtiene el alto de la figura"""
        return self._alto

    @alto.setter
    def alto(self, valor):
        """
        Establece el alto de la figura con validación.

        Args:
            valor (float): Nuevo valor de alto

        Raises:
            ValueError: Si el valor no es mayor que 0
        """
        if valor <= 0:
            raise ValueError(f'El alto debe ser mayor que 0. Valor recibido: {valor}')
        self._alto = valor

    def area(self):
        """
        Calcula el área de la figura.

        Returns:
            float: Área calculada (ancho * alto)
        """
        return self._ancho * self._alto

    def perimetro(self):
        """
        Método abstracto para calcular el perímetro.
        Debe ser implementado por las clases hijas.

        Raises:
            NotImplementedError: Si no es implementado por la clase hija
        """
        raise NotImplementedError('El método perimetro() debe ser implementado por la clase hija')

    def __str__(self):
        """
        Representación en string de la figura.

        Returns:
            str: Descripción de la figura con sus dimensiones
        """
        return f'FiguraGeometrica [ancho={self._ancho}, alto={self._alto}]'


if __name__ == '__main__':
    # Pruebas de la clase base
    print('=== Prueba FiguraGeometrica ===')
    figura = FiguraGeometrica(10, 5)
    print(figura)
    print(f'Área: {figura.area()}')
    print(f'Ancho: {figura.ancho}')
    print(f'Alto: {figura.alto}')

    # Prueba de validación
    try:
        figura.ancho = -5
    except ValueError as e:
        print(f'Error capturado: {e}')
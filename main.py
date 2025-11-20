from datetime import datetime
from cuadrado import Cuadrado
from rectangulo import Rectangulo


def sumar_areas(figuras: list) -> float:
    """
    Suma las áreas de una lista de figuras geométricas.

    Args:
        figuras (list): Lista de objetos FiguraGeometrica

    Returns:
        float: Suma total de las áreas
    """
    total = 0
    for figura in figuras:
        total += figura.area()
    return total


def sumar_perimetros(figuras: list) -> float:
    """
    Suma los perímetros de una lista de figuras geométricas.

    Args:
        figuras (list): Lista de objetos FiguraGeometrica

    Returns:
        float: Suma total de los perímetros
    """
    total = 0
    for figura in figuras:
        total += figura.perimetro()
    return total


def imprimir_separador(titulo: str = ''):
    """Imprime un separador visual con título opcional"""
    print('\n' + '=' * 70)
    if titulo:
        print(f'  {titulo}')
        print('=' * 70)


def main():
    """Función principal del programa"""

    # Mostrar fecha y hora de ejecución
    print('\n' + '*' * 70)
    print(f'  TALLER POO - FIGURAS GEOMÉTRICAS')
    print(f'  Fecha y Hora: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}')
    print('*' * 70)

    # ========== CREAR CUADRADOS ==========
    imprimir_separador('CREACIÓN DE CUADRADOS')

    cuadrado1 = Cuadrado(5)
    cuadrado2 = Cuadrado(8)

    print(f'\n{cuadrado1}')
    print(f'  Área: {cuadrado1.area()}')
    print(f'  Perímetro: {cuadrado1.perimetro()}')

    print(f'\n{cuadrado2}')
    print(f'  Área: {cuadrado2.area()}')
    print(f'  Perímetro: {cuadrado2.perimetro()}')

    # ========== CREAR RECTÁNGULOS ==========
    imprimir_separador('CREACIÓN DE RECTÁNGULOS')

    rectangulo1 = Rectangulo(10, 5)
    rectangulo2 = Rectangulo(15, 3)

    print(f'\n{rectangulo1}')
    print(f'  Área: {rectangulo1.area()}')
    print(f'  Perímetro: {rectangulo1.perimetro()}')

    print(f'\n{rectangulo2}')
    print(f'  Área: {rectangulo2.area()}')
    print(f'  Perímetro: {rectangulo2.perimetro()}')

    # ========== MODIFICACIÓN DE VALORES ==========
    imprimir_separador('MODIFICACIÓN DE VALORES')

    print('\nModificando cuadrado1.lado de 5 a 12...')
    cuadrado1.lado = 12
    print(f'{cuadrado1}')
    print(f'  Nueva Área: {cuadrado1.area()}')
    print(f'  Nuevo Perímetro: {cuadrado1.perimetro()}')

    print('\nModificando rectangulo1 (ancho=20, alto=10)...')
    rectangulo1.ancho = 20
    rectangulo1.alto = 10
    print(f'{rectangulo1}')
    print(f'  Nueva Área: {rectangulo1.area()}')
    print(f'  Nuevo Perímetro: {rectangulo1.perimetro()}')

    # ========== VALIDACIÓN DE ERRORES ==========
    imprimir_separador('VALIDACIÓN DE ERRORES (Encapsulamiento)')

    print('\nIntentando crear un cuadrado con lado negativo (-5)...')
    try:
        cuadrado_invalido = Cuadrado(-5)
    except ValueError as e:
        print(f'  ✓ Error capturado correctamente: {e}')

    print('\nIntentando crear un rectángulo con alto = 0...')
    try:
        rectangulo_invalido = Rectangulo(10, 0)
    except ValueError as e:
        print(f'  ✓ Error capturado correctamente: {e}')

    print('\nIntentando asignar ancho negativo a rectangulo2...')
    try:
        rectangulo2.ancho = -8
    except ValueError as e:
        print(f'  ✓ Error capturado correctamente: {e}')

    # ========== POLIMORFISMO ==========
    imprimir_separador('DEMOSTRACIÓN DE POLIMORFISMO')

    # Lista de figuras mezcladas
    figuras = [cuadrado1, cuadrado2, rectangulo1, rectangulo2]

    print('\nLista de figuras:')
    for i, figura in enumerate(figuras, 1):
        print(f'  {i}. {figura}')

    # Sumar áreas usando polimorfismo
    total_areas = sumar_areas(figuras)
    print(f'\n✓ Suma total de áreas: {total_areas}')

    # Sumar perímetros usando polimorfismo
    total_perimetros = sumar_perimetros(figuras)
    print(f'✓ Suma total de perímetros: {total_perimetros}')

    # ========== RESUMEN FINAL ==========
    imprimir_separador('RESUMEN FINAL')

    print('\nDetalles de todas las figuras:')
    print(f'\n{"Figura":<20} {"Área":<15} {"Perímetro":<15}')
    print('-' * 50)
    for figura in figuras:
        nombre = str(figura).split('[')[0].strip()
        print(f'{nombre:<20} {figura.area():<15.2f} {figura.perimetro():<15.2f}')

    print(f'\n{"TOTALES:":<20} {total_areas:<15.2f} {total_perimetros:<15.2f}')

    # Finalización
    print('\n' + '*' * 70)
    print('  EJECUCIÓN COMPLETADA EXITOSAMENTE')
    print('*' * 70 + '\n')


if __name__ == '__main__':
    main()
from mayday import *

def test_lee_desastres(fichero):
    print(len(fichero))
    print("Los dos primeros son:")
    print(fichero[:2])
    print("Los dos últimos son:")
    print(fichero[-2::])

def test_desastres_con_fallecidos_en_tierra(maydays:list[Desastre], n: int | None):
    print(f"\nLos {n} desastres con más fallecidos en tierra son: ")
    print(desastres_con_fallecidos_en_tierra(maydays, n))

def test_decada_mas_colisiones(desastres: list[Desastre]) -> tuple[int, int]:
    print("La década de", decada_mas_colisiones(desastres)[0], "fue la peor, con", decada_mas_colisiones(desastres)[1], "desastres con colisiones de aeronaves.")

def test_mayor_periodo_sin_desastres(desastres: list[Desastre], operacion: str | None = None) -> None:
    resultado = mayor_periodo_sin_desastres(desastres, operacion)
    inicio, fin, dias = resultado
    if operacion is None:
        print(f"El mayor periodo sin desastres comienza el {inicio}, termina el {fin} y dura {dias} días.")
    else:
        print(f"El mayor periodo sin desastres durante la operación {operacion} comienza {inicio}, termina el {fin} y dura {dias} días.")

def test_estadisticas_por_operacion(desastres: list[Desastre], limite_tasa_supervivencia:float|None=None) ->dict[str,tuple[int,float,float]]:
    if limite_tasa_supervivencia is None:
        print("\nLas estadísticas por operación son: ")
        print(estadisticas_por_operacion(desastres))
    if limite_tasa_supervivencia is not None:
        print(f"\nLas estadísticas por operación con tasa de supervivencia menor a {limite_tasa_supervivencia} son: ")
        print(estadisticas_por_operacion(desastres, limite_tasa_supervivencia))

def test_modelo_mas_siniestros(desastres: list[Desastre]) ->str:
    print("\nEl modelo implicado en mayor número de desastres aéreos es", modelo_mas_siniestros(desastres))




if "__main__" == __name__:
    fichero = lee_desastres("data/Mayday.csv")
    test_lee_desastres(fichero)
    test_desastres_con_fallecidos_en_tierra(fichero, 3)
    test_decada_mas_colisiones(fichero)
    test_mayor_periodo_sin_desastres(fichero, "Landing")
    test_estadisticas_por_operacion(fichero, 0.15)
    test_modelo_mas_siniestros(fichero)
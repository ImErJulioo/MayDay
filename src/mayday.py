from typing import NamedTuple
from datetime import datetime, date, time
import csv

Vuelo = NamedTuple("Vuelo",     
  [("operador", str), # Compañía aérea que operaba el vuelo (opcional)
   ("codigo", str),   # Código de vuelo (opcional)
   ("ruta", str),     # Ruta del vuelo (opcional)
   ("modelo", str)])  # Modelo de avión que operaba el vuelo (opcional)

Desastre   = NamedTuple("Desastre",     
  [("fecha", date),                 # Fecha del desastre aéreo
    ("hora", time | None),        # Hora del desastre (opcional)  
    ("localizacion", str),        # Localización del desastre
    ("supervivientes",int),       # Supervivientes
    ("fallecidos",int),           # Fallecidos    
    ("fallecidos_en_tierra",int), # Fallecidos en tierra (no eran pasajeros del vuelo)
    ("operacion",str),        # Momento operativo del vuelo cuando ocurrió el desastre   
    ("vuelos", list[Vuelo])]) # Vuelos implicados en el desastre

def lee_desastres(ruta:str)->list[Desastre]:
    with open(ruta, "rt", encoding="utf-8") as f:
        lector = csv.reader(f, delimiter=";")
        next(lector)
        mayday=[]
        for fecha, hora, localizacion, operador, codigo, ruta, modelo, supervivientes, fallecidos, fallecidos_en_tierra, operacion in lector:
            fecha = parsea_fecha(fecha)
            hora = parsea_hora(hora)
            localizacion = str(localizacion)
            supervivientes = int(supervivientes)
            fallecidos = int(fallecidos)
            fallecidos_en_tierra = int(fallecidos_en_tierra)
            operacion = str(operacion)
            vuelos = parsea_vuelos(operador, codigo, ruta, modelo)
            tupla = Desastre(fecha, hora, localizacion, supervivientes, fallecidos, fallecidos_en_tierra, operacion, vuelos)
            mayday.append(tupla)
        return mayday





def parsea_fecha(fecha:str) -> date:
    return datetime.strptime(fecha, "%d/%m/%Y").date()

def parsea_hora(hora:str) -> time:
    result = None
    if len(hora) > 0:
        result = datetime.strptime(hora, "%H:%M").time()
    return result

def parsea_vuelos(operadores: str, codigos: str, rutas: str,\
modelos: str) -> list[Vuelo]:
    result = []
    operadores = operadores.split("/")
    codigos = codigos.split("/")
    rutas = rutas.split("/")
    modelos = modelos.split("/")
    for operador, codigo, ruta, modelo in zip(operadores, codigos, rutas, modelos):
        result.append(Vuelo(operador,codigo,ruta,modelo))
    return result

def desastres_con_fallecidos_en_tierra(maydays:list[Desastre], n: int | None):
    res = []
    for mayday in maydays:
        if mayday.fallecidos_en_tierra>0:
            tupla = (mayday.localizacion, mayday.fecha, mayday.hora, mayday.fallecidos_en_tierra)
            res.append(tupla)
    return sorted(res, key=lambda x:x[3], reverse=True)[:n]

def decada_mas_colisiones(desastres: list[Desastre]) -> tuple[int, int]:
    conteo_por_decada = {}
    for desastre in desastres:
        if len(desastre.vuelos) >= 2: # Solo cuentan los desastres con colisión (2 o más vuelos)
            decada = (desastre.fecha.year // 10) * 10
            conteo_por_decada[decada] = conteo_por_decada.get(decada, 0) + 1
    decada_peor = max(conteo_por_decada.items(), key=lambda x: x[1]) # Buscar la década con mayor número de colisiones
    return decada_peor

def mayor_periodo_sin_desastres(desastres:list[Desastre],operacion:str|None=None)-> tuple[date, date, int]:
    f2 = 0
    lista = []
    for desastre in desastres:
        if desastre.operacion==operacion or operacion is None:
            if f2 != 0:
                f1 = desastre.fecha
                dias = (f1-f2).days
                tupla =  (f2, f1, dias)
                lista.append(tupla)
            f2 = desastre.fecha
    mejor_periodo = max(lista, key=lambda x:x[2])
    return mejor_periodo

def estadisticas_por_operacion(desastres: list[Desastre], limite_tasa_supervivencia:float|None=None) ->dict[str,tuple[int,float,float]]:
    acumulado: dict[str, tuple[int, int, int]] = {}
    for desastre in desastres:
        personas = desastre.supervivientes + desastre.fallecidos
        if personas == 0:
            continue
        tasa_supervivencia = desastre.supervivientes / personas
        if limite_tasa_supervivencia is None or tasa_supervivencia <= limite_tasa_supervivencia: # filtro por límite si existe
            op = desastre.operacion
            contador, suma_sup, suma_fall = acumulado.get(op, (0, 0, 0))
            acumulado[op] = (
                contador + 1,
                suma_sup + desastre.supervivientes,
                suma_fall + desastre.fallecidos
            )
    resultado: dict[str, tuple[int, float, float]] = {} # construir resultado final con medias
    for op, (contador, suma_sup, suma_fall) in acumulado.items():
        resultado[op] = (
            contador,
            suma_sup / contador,
            suma_fall / contador
        )
    return resultado

def modelo_mas_siniestros(desastres: list[Desastre]) ->str:
    lista = []
    for desastre in desastres:
        for vuelo in desastre.vuelos:
            lista.append(vuelo.modelo)
        elemento = max(set(lista), key=lista.count)
    return elemento

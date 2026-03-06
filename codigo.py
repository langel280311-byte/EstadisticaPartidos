#ESTADISTICAS DEL YUYU 2025-2

print("--- ESTADISTICAS DEL JUNIOR 2025-2 --- ")

partidos= int(input("cuantos partidos jugo el junior: "))


ganados= 0
empatados= 0
perdidos= 0
goles_a_favor= 0
goles_en_contra= 0
puntos= 0



for i in range(partidos):
    print("partidos", i + 1)

    gf= int(input("goles del equipo: "))
    gc= int(input("goles en contra: "))
     
    goles_a_favor += gf
    goles_en_contra += gc

    if gf > gc:
        ganados = ganados + 1
        puntos = puntos + 3
    
    elif gf == gc:
        empatados = empatados + 1
        puntos = puntos + 1
    else:
        perdidos = perdidos + 1

diferencia_de_gol= gf - gc


print("""--------------------------------
--------------------------------
---estadisticas del equipo------
--------------------------------
--------------------------------""")
print("partidos jugados: ", partidos) 
print("partidos ganados: ", ganados)
print("partidos empatados: ", empatados)
print("partidos perdidos: ", perdidos)
print("goles a favor: ", goles_a_favor)
print("goles en contra: ", goles_en_contra)
print("diferencia de gol: ", diferencia_de_gol)
print("total puntos: ", puntos)

from funciones import tipo_de_plan

salir = False
print("Bienvenido a fitpass, a continuacion deberas elegir una de las opciones del menú")
print("----------------------------------------")
print("========== MENÚ PRINCIPAL ==========")
print("1. cupos por tipo de plan")
print("2. Búsqueda de planes por rango de precio")
print("3. Actualizar precio de plan")
print("4. Agregar plan")
print("5. Eliminar plan")
print("6. Salir")
print("=====================================")

opt = int(input("selecciona una opcion: "))

if opt == 1:
    tipo_de_plan(opt)
       
    

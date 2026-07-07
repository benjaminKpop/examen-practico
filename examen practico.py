def nombre_plan(valor):
  nombre_plan =  input("ingrese el nombre del plan de la membresia que desea: ")
  return nombre_plan != ""


def tipo_de_plan(valor):
    plan = False
    tipo_de_plan = ["mensual", "trimestral", "anual"]
    opt = (input("ingresa el tipo de plan que desea: "))
    if not opt in tipo_de_plan:
        print("error, este  tipo no esta en el plan")
    
    

def duraccion_meses(valor):
    duraccion_meses = int(input("ingrese la duraccion en meses: "))
    return duraccion_meses > 0

def acceso_piccina(valor):
    acceso_piccina = input("el plan incluye acceso a la piccina? responde con (s) si es si o con (n) si es no: ")
    if acceso_piccina == "s":
        acceso_piccina = True
    elif acceso_piccina == "n":
        acceso_piccina = False
    else:
        print("el dato ingresado no corresponde a alguna de las opciones disponibles, porfavor  reintente")

        
def incluye_clases(valor):
    incluye_clases = input("el plan incluye acceso a clases grupales? responde con (s) para si y con (n) para no:  ")
    if incluye_clases == "s":
        incluye_clases = True
    elif incluye_clases == "n":
        incluye_clases = False
    else:
        print("el dato ingresado no corresponde a alguna de las opciones disponibles, porfavor reintente ")

def horario(valor):
    horario = input("indique la franja horaria disponible del plan ")
    return horario != ""
    
def planes():
    
        
    planes = {
        ("nombre del plan"): [nombre_plan], 
        ("tipo de plan"): [tipo_de_plan], 
        ("duraccion_meses"): [duraccion_meses], 
        ("acceso a piccina"): [acceso_piccina],
        ("acceso a clases"): [incluye_clases],
        ("horario"): [horario]
        
        }
    print(planes)
 
 
 
def precio(valor):
    precio = int(input("indique el precio mensual del plan en  pesos : $"))
    return precio > 0

def cupos(valor):
    cupos = int(input("ingrese la cantidad de  cupos de inscripcion disponibles "))
    return precio >= 0




def inscripciones():
    
    inscripciones = {
        ("precio"): [precio],
        ("cupos disponibles"): [cupos]
        
    }
    
    
    
    
    
     
     
        
    
    





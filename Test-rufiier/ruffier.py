def ruffier_index(P1, P2, P3):
    Ir = (4 * (P1 + P2 + P3)-200)/10
    return Ir

def neud_level(age):
    return 21 -((min(age, 15) - 7) // 2) * 1.5

def ruffier_result (r_index, level):
    if r_index >= level: #instatisfactorio lvl 0
        return 0
    elif r_index >= level -4: # Débil lvl 1
        return 1
    elif r_index >= level-9: # Satisfactorio lvl 2
        return 2
    elif r_index >= level-14.5: #Bueno lvl 3
        return 3
    elif r_index < level-14.5: #Alto lvl 4 #No valdría aquí un else?
        return 4
    
def test(P1, P2, P3, age):
    indice = ruffier_index(P1, P2, P3) 
    nivel = neud_level(age)
    resultado = ruffier_result(indice, nivel)
    return resultado
    # Estos se han de añadir después
    #txt_index 
    #txt_workheart


def producto(case1,case2):
    producto = case1*case2
    
    
    if producto <= 1000:
        return producto
    else:
        return case1+case2
    



resultado = producto(20,30)

print(resultado)
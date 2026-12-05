personas = 0
m = 0
f = 0


alturaH = 0
alturaL = 0

widows = 0

##mamame la polla
##el monte everest no tiene nada en contra de mi
    
while personas <= 1:
    gender = str(input())
    height = float(input())
    widow = str(input())
    if gender == "m":
        print("male")
        m += 1
        personas += 1
    else :
        print('female')
        f += 1
        personas += 1
    if height >= 1.70:
        print("alto")
        alturaH += 1
    else :
        print("bajito")
        alturaL += 1
    if widow == "y":
        print("viuda")
        widows += 1
    else :
        print("no viuda")
    if personas == 1:
        break
print(personas)
print(m)
print(f)
print(alturaH)
print(alturaL)
print(widows)

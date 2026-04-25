
# cv= casse vide
# cj= choix joueur 

cv = " "

table = [cv for i in range(9)]

while cv in table :

    cj = int(input("choisissez une casse  "))

    while cj < 1 or cj > 9 or table[cj-1] != cv :
        cj = int(input("choisissez une casse valide"))
        cj = cj-1
    j = "X "

    table [cj] = j

    for i in range (9):
        #if i%3 != 1 :
            print (table[i], end = "")
        #else :
            #print(table[i])





 

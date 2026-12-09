n= int(input('Enter number of things:'))
i =1
total_price =0

while i <=n:
     
    rice =int(input('Enter a  rice quantity in kilo:'))
    price =0
    r_250gm = 30
    r_1kil0 = r_250gm *4
    if rice ==250:
        price = price + r_250gm
    elif(rice == 500):
        price = price + r_250gm *2
    else:
        price = price + r_250gm *4
    print(price)

    print('##################') 
    
    soap = int(input('Which soap you want:'))
    soap_price=10
    i=1
    while i <=soap:
        soaps_price = soap_price * i
        i += 1
    print(soaps_price)

    print('##################') 

    sugar = int(input('Enter a sugar in kilo:'))

    sugar_price =0
    r_250gm = 25
    r_1kil0 = r_250gm *4
    if sugar ==250:
        sugar_price = sugar_price + r_250gm
    elif(sugar == 500):
     sugar_price = sugar_price + r_250gm *2
    else:
        sugar_price = sugar_price + r_250gm *4

    print(sugar_price)

    print('##################') 

    wheat = int(input('Enter a wheat in kilo:'))
    kilo = 50
    i =1
    while i <= wheat:
        wheat_price = kilo * i
        i += 1
    print(wheat_price)
    total_price = price + soaps_price + sugar_price + wheat_price

    print('###################')

print('total_price of grosary is',total_price)


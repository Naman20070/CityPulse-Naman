def sumoftwo(a,b):
    return a + b

print(sumoftwo)

def temp_monitor(T):
    for temp in T:
        if temp >= 35:
            print("Too Hot Stay Inside!!")
        elif temp > 20 and temp < 35:
            print("Moderate Temperate")
        else:
            print ( "Cold Temperate" )

T = [10,23,21,54,39,32,19,28,46]
temp_monitor(T)

def findsumto100(T):
    for temp in T:
        if 100-temp in T:
            print(f"Got {temp} and {100-temp}")
            return True

findsumto100(T)

def countto100(T):
    while count!=100:
        count+=1
        print(count)

def hello():
    while True:
        put = input("press 1 for hello , 2 to end")
        if put == 1:
            print("Hello")
        elif put == 2:
            break
        else:
            print("Invalid input")
        
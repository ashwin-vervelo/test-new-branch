for i in range(20):
    if (
        i%2 == 0
        or i%3  == 0
        or i%5  == 0
        or i%7  == 0
        or i%11 == 0
    ):
        continue
    
    else:
        print(i)
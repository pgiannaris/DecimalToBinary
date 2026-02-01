done = False
binaryLocations = []
finalBinary = []
def binaryLoop(inputNum):
    x = inputNum.bit_length() - 1
    print(f"2^{x}")
    print(inputNum - (2 ** x))
    binaryLocations.append(x)
    if (inputNum - (2 ** x) == 0):
        print("done")
        binaryLocations.sort()
        binaryLocations.reverse()

        for _ in range(0,binaryLocations[0]+1):
            finalBinary.append(0)
        for location in binaryLocations:
            finalBinary[location] = 1
        finalBinary.reverse()
    else:
       binaryLoop(inputNum - (2 ** x))

binaryLoop(1024)
print(binaryLocations)
print(finalBinary)
    
    

import math

with open('ALU.bin','wb') as file:
    bytes = []
    for i in range(0,2048):
        carryIn = i % 2
        inputA = int(i / 2) % math.pow(2,4)
        inputB = int(i / math.pow(2,5)) % math.pow(2,4)
        opCode = int(i / math.pow(2,9))

        output = 0

        if(opCode == 0):
            output = inputA + inputB + carryIn
            #print(inputA,inputB,output)
        if(opCode == 1):
            output = inputA - inputB + carryIn
        if(opCode == 2):
            output = inputA * 2
        if(opCode == 3):
            output = inputA / 2

        output = int(output % 128)

        smallOutput = int(output % 16)

        if (smallOutput == 0):
            output = output + 128

        bytes.append(output)
    file.write(bytearray(bytes))
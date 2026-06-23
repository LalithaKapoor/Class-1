#attendce = [
    [1,1,0,1,1],
    [1,0,0,1,0],
    [1,1,1,1,1]
]
#for i in range(len(attendce)):
    #count = 0

    #for day in attendce[i]:
        #if day == 1:
            #count += 1
        #else:
            #count += 0    
   
    #print (count)             

farm = [
    [5,3,2],
    [4,6,1],
    [7,2,8]
]
for i in range (len(farm)):
    count = 0

    for tree in farm[i]:
        if tree == 1:
            count += 1
        elif tree == 2:
            count += 2
        elif tree == 3:
            count += 3
        elif tree == 4:
            count += 4
        elif tree == 5:
            count += 5
        elif tree == 6:
            count += 6
        elif tree == 7:
            count += 7
        else:
            count += 8                          


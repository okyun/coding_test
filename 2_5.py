from collections import *
result = [0] *(4+6+1)


for i in range(1,4+1):
    for j in range(1,6+1):
        result[i+j]+=1

max= 0 
for i in result:
    if(i> max):
        max = i
for i in range(len(result)):
    if(result[i]==max):
        print(i)    
        
        



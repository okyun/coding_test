list = [13, 15 ,34, 23, 45 ,65 ,33, 11 ,26, 42]
list= sorted(set(list),reverse=True)
n = len(list)
sum = []

for i in range(n):
    for j in range(i+1,n):
        for m in range(j+1,n):
            sum.append(list[i]+list[j]+list[m])
            
          
          
sum = sorted(sum,reverse=True)

print(sum[2])
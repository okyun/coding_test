input = [45 ,73, 66, 87 ,92 ,67 ,75 ,79, 75 ,80]
enu_list = list(enumerate(input))
sorted_enu_list= sorted(enu_list,key=lambda x:x[1])
sum = 0
for i in input:
    sum += i
average = int(sum/len(input)+0.5)
result = 0
for index,value in sorted_enu_list:
   if(average <= value):
       result = index +1
       break
           
print(average)
print(result)

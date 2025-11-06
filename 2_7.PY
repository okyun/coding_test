a = 20
ch=[0]*(a+1)
cnt =0
for i in range(2,a+1):
    if ch[i]==0:
        cnt+=1
        for j in range(i,a+1,i):
            ch[j]=1
            
            
            
print(cnt)
# 소수 구하기 
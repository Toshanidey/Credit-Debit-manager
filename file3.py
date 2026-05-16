counnt=0
with open("practice.txt","r")as f:
    data=f.read()
    
    nums=data.split(",")
    for val in nums:
        if(int(val)%2==0):
            counnt +=1
print(counnt) 
  
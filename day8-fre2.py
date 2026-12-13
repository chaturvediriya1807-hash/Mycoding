numbers=[2, 3, 2, 5, 3, 2, 7, 5]
seen=[]
count=0

for i in numbers :
    if i not in seen :
        seen.append(i)

        count=0

        for j in numbers :
           if i ==j :
              count = count+1
             
           if count >=2 :  
                  print(i,"appears",count,"times")


print((seen))
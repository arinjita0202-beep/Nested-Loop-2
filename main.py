#take two input from user
lower=int(input("Please enter the lower range: "))
upper=int(input("Please enter the upper range: "))
print('Prime no. between',lower,'and',upper,'are')
#iterate loop for lower limit to uper limit
for num in range(lower,upper+1):
    #all prime numbers are greater than 1
    if num>1:
        for i in range(2,num):
            if(num%1)==0:
                break
        else:
            print(num)

#Details
print('Aadarsh Patel')
print('PU02325EUGBTAR018')

#Reverse number
n=int(input('Enter the number'))
s=0
while n>0:
    r=n%10
    s=s*10+r
    n=n//10
print(s)

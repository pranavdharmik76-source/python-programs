
num=int(input('length no dal:'))
num2=int(input('breath no dal:'))
greater=max(num,num2)
print('greater no is is:',greater)

num=int(input('side dal:'))
sum=(num**2)
print('area is:',sum)

num=int(input('length no dal:'))
num2=int(input('breath no dal:'))
if num>num2:
    print('num is greater')
elif num<num2:
    print('num2 is greater')
else:
    print('both are equal')



num=float(input('length no dal:'))
num2=float(input('breath no dal:'))
if num>=75 and num2>=10:
    print('done')
   
elif num>75 or num2>10:
    if num<75:
        print('clearence')
    else :
         print('ex intr')

else :
    print('padhai kro')

#insert method is used to insert an element at a specific index in the list.
mylist=[1,2,3,4,5]
mylist.insert(2,10) 
print(mylist)
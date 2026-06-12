
'''

pin=1234
for i in range(5):
    e_pin=int(input("Enter the pin"))
    if e_pin==pin:
        print("unlock the phone")
        break
    else:
        print("incorrect pin")
else:
    print("Try again,after 60 seconds")
     



'''



'''


l=[1,2,3,4,5,6,7]
search=int(input("Enter the element:"))

for i in range(len(l)):
    if l[i]==search:
       print(f'{search} is found at index-{i}')
       break
else:
    print(f'{search} is not found')




'''

'''


password= input("Enter the password:")
if len(password)>=8:
    s=set()
    for i in password:
        if i.isupper():
            s.add('u')
        elif i.islower():
            s.add('l')
        elif i.isdigit():
            s.add('d')
        else:
            s.add('s')
    if len(s)==4:
        print("strong password")
    else:
        print("weak password")
else:
    print("weak password")



'''




#while loop

#assretion error

'''

status=None
assert status!=None,"You need to update the status"
print(status)



'''



'''

name='abc'
batch=55
age=21
assert (name!=None and batch!=None and age!=None),"You need to update the data"
print(name,batch,age)



'''

#while loop

'''

i=1
while i<11:
    print(i)
    i+=1

'''

'''

l=[1,2,3,4,5,6,7]
i=0
while i<len(l):
    print(l[i])
    i+=1


'''




l=[1,0,0,2,3,4,0,0,2,0,0,1,0,50,2,0,23]


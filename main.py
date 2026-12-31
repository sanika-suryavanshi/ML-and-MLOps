print("hello world")
a=5
b=int(input())
print(type(a))
name="Sanika"
print(type(name))

a=b=c= 100

x=1
y=2.5
z="python"
x,y,z=1,2.5,"python"
print(x,y,z)


n = int(input("Enter a number: "))
print(n)
while n != 1:
    
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1

    print(n)



#   A number can be said as a strong number when the sum of the factorial of the individual digits is equal to the number.
# for exammple,145 is a strong number. 1!+4!+5!=145.



# example of list
a=[1,2,3,4,5]
print(a)

#different datatypes allow in list
b=[1,2.5,"python",True]
print(b)

#Access List Elements (Indexing)
a=[10,20,30,40]
print(a[0])

#Negative indexing
a=[10,20,30,40]
print(a[-1])
print(b[-2])

#list slicing
a=[10,20,30,40]
print(a[1:3])

a=[10,20,30,40]
print(a[2:5])


a=[10,20,30,40,50]
a[2]=60
print(a)
a.append(60)
a.insert(1,40)
print(a)

a=[10,20,30,40,50]
a.remove(20)
print(a)


a=[10,20,30,40,50]
a.pop(2)
print(a)

student={
    "name":"sanika",
    "age":20,
}
print(student["name"], student["age"])



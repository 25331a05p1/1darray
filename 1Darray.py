import numpy
a=numpy.array((1,2,3,5,6))
b=numpy.array({1,2,3})
print(a)
print(b)
#index
print("1st element",a[0])
print("last element",a[-1])
#print("all elements",a[:])
#slicing
print(a[1:3])
print("all elements",a[:])
#here we use step
print(a[::2])
print(a[0:5:2])
#operations
#Arthematic operations
k=numpy.array([1,2,3,4,5,6,7])
k=k+2
print("addition operation",k)
k=k*2
print("multiply operation",k)
k=k/2
print("division operation",k)
k=k-2
print("substraction operation",k)
#sorting
arr=numpy.array([23,1,34,23,2,4])
array=numpy.sort(arr)
print(array)
#using arange,linespace,zeros and ones
c=numpy.arange(10) d=numpy.arange(1,5)
e=numpy.arange(10,1,-1)
print(c)
print(d)
print(e)
f=numpy.linspace(1,10,5)
print(f)
g=numpy.zeros(5)
print(g)
h=numpy.ones(5)
print(h)

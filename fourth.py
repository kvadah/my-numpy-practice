import numpy as np

mat = np.random.randint(-10,10,size=(5,5))
print(mat)

#print(mat[mat[:,:]<=]==0)

array1= np.array([20,12,45,23,46,57,43])
print(array1[array1>25])



data = np.array([
    [25, 5000, 2],
    [30, 7000, 5],
    [22, 4000, 1],
    [35, 9000, 8],
    [28, 6000, 3]
])

print (f" mean salary is {np.mean(data[:,1])}")
print (f" max experience is {np.max(data[:,2])}")
print(data[(data[:,1]>5000) & (data[:,2]>=3)])


print (f" mean salary is {np.mean(data[:,1])}")
arr = np.array([10, 20, 30, 1000, 40, 50])
arr_mean = np.mean(arr)
arr[arr<25]=arr_mean
print(arr)

#print(data[data[:,1]>5000]

#brodcasting

data = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
scale = np.array([1,10,100])
print(data*scale)
data = np.array([
    [1,2,3],
    [4,5,6]
])

# print(data[(data[1]-np.min(data))/(np.max(data)- np.min(data))])
data = np.array([
    [10,20,30],
    [5,5,5],
    [50,10,4]
])
data = np.sum(data,axis=1)
print(data)
print(np.argmax(data))
data = np.array([
    [10,20,30],
    [5,5,5],
    [50,10,4]
])
data = np.sum(data,axis=0)
print(data)
print(np.argmax(data))

A = np.array([
    [1,2],
    [3,4],
    [5,6]
])
print(f" argmax {np.argmax(A)}")
print(A)
print(A.T)
print(A@A.T)
arr = np.array([5,10,15,20,25,30])
arr[arr%2==0]=0
print(arr)

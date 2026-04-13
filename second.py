import numpy as np
a =np.array([1,2,3,4])
b=np.array([5,6,7,8])
c=a+b
print(c)
matrix = np.array([
    [[1,2,6],[3,4,12],[7,8,7]],
    [[5,4,9],[6,7,13],[9,10,14]],
    [[7,9,15],[8,4,12],[11,12,21]],
    [[7,9,15],[8,4,12],[11,12,21]]
])
mat = np.array([
    [3,5,6,7],
    [9,4,5,2],
    [11,8,3,7]
])
data = np.array([
    [25,5000,1200],
    [30,7000,3100],
    [22,4000,2000],
    [35,9000,4200]
])
#print(data[data[:,1]>6000][:,0:2])
#print(mat[mat[:,1]%2==0])


students = np.array([[3,529,3.55],
                    [4,610,3.91],
                    [5,423,3.1],
                    [5,200,2.55],
                    [6,298,1.98],
                    [6,588,3.7]])
# let's do some computations(filtering here
sum1 = np.array([10,20,30,40])
sum2 = np.array([11])
print(sum1+sum2)


weighs = np.array([0.2,0.3,0.5])

features = np.array([[1,2,3],[4,5,6],[7,8,9]])
features=features*weighs
features=np.sum(features,axis=1)
print("features")
print(features)
print(students[students[:,2]<2.8 ])
print(np.min(students[:,1]))



matrix1=np.array([[1,2,3],[4,5,6],[7,8,9]])
matrix2=np.array([[9,8,7],[6,5,4],[3,2,1]])
print("dot product")
print(np.dot(matrix1,matrix2))
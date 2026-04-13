import numpy as np
print("hello")

array1= np.array([4,5,6,7,9,10,1,2,3,4,5])
print(array1*2)
print(array1[:6])
print(np.std(array1))


matrix1 =np.array([
    [5,3,7,8,6],
    [6,12,3,3,4],
    [7,6,11,8,3],
    [1,9,21,5,2],
    [14,6,33,2,1],
])
print(matrix1[matrix1[:,3]>5])
print(np.mean(matrix1[0:1]))
print(matrix1.shape)

min=np.min(matrix1)
max=np.max(matrix1)
print((matrix1-min)/(max-min))
m_mean=np.mean(matrix1)
m_std=np.std(matrix1)

print((matrix1-m_mean)/m_std)

identity = np.eye(5)
print(identity)

labels=np.array([3,4,1,0,2])
print(labels)
print(identity[labels])

observations = np.random.randint(0,100,size=(5,3))
target = np.random.randint(0,100,size=3)
difference = observations-target
print(observations)
print(target)
print(difference)
squared = np.square(difference)
print(squared)
sumed = np.sum(squared,axis=1)
print(sumed)
sum_squared = np.sqrt(sumed)
print(sum_squared)
closest_index = np.argmin(sum_squared)
print(closest_index)
print(f"closest distance {closest_index}")
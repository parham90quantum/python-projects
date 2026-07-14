import numpy

numpy.random.seed(43)

feature_vector=numpy.arange(5,12+5)
feature_matrix=numpy.random.randint(10, size=(3,4))


print(f"ndim in feature_vector: {feature_vector.ndim}")
print(f"ndim in feature_matrix: {feature_matrix.ndim}")


print(f"shape in feature_vector: {feature_vector.shape}")
print(f"shape in feature_matrix: {feature_matrix.shape}")


print(f"size in feature_vector: {feature_vector.size}")
print(f"size in feature_matrix: {feature_matrix.size}")


print(f"dtype in feature_vector: {feature_vector.dtype}")
print(f"dtype in feature_matrix: {feature_matrix.dtype}")


print(feature_matrix[1,2])
print()

print(feature_matrix[0,::])
print()

print(feature_matrix[::,-1])
print()

print(feature_matrix[0:2,(-2,-1)])
print()

new_feature_vector=feature_vector.reshape(4,3)
print(new_feature_vector)

print()

new_feature_matrix=feature_matrix.flatten()
print(new_feature_matrix)

print()

matrix_ones = numpy.ones((3,4), dtype=int)
print(matrix_ones)

print()

vertically_stack = numpy.vstack((feature_matrix, matrix_ones))
print(vertically_stack)

print()

column_vector = numpy.array([[10], [20], [30]])
horizontally_stack = numpy.hstack((feature_matrix, column_vector))
print(horizontally_stack)
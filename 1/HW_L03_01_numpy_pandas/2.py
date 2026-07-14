import numpy


numpy.random.seed(101)
print("\/"*10)


scores=numpy.random.randint(high=100,low=50,size=(15,3))
print(f"scores:\n{{{scores}}}")
print("/"*100)


mean_per_test=scores.mean(axis=0)
print(f"Average of each test (column):\n{{{mean_per_test}}}")
print("/"*100)


std_per_test=scores.std(axis=0)
print(f"Standard deviation of each test:\n{{{std_per_test}}}")
print("/"*100)


third_test_max=numpy.max(scores[:,2])
print(f"Highest score in the third test:\n{{{third_test_max}}}")
print("/"*100)


mean_per_student=scores.mean(axis=1)
print(f"Average per student (row):\n{{{mean_per_student}}}")
print("/"*100)


curved_scores=scores.copy()
curved_scores[:,0]=curved_scores[:,0]+5
print(f"Scores after adding 5 to the first test (column 0):\n{{{curved_scores}}}")
print("/"*100)


mean=scores.mean(axis=0)
print(f"Average of each test (for normalization):\n{{{mean}}}")
print("/"*100)


std=scores.std(axis=0)
print(f"Standard deviation of each test (for normalization):\n{{{std}}}")
print("/"*100)


normalized_scores=(scores-mean)/std
print(f"Normalized scores:\n{{{normalized_scores}}}")
print("/"*100)


normalized_mean=normalized_scores.mean(axis=0)
print(f"Average of each column after normalization:\n{{{normalized_mean}}}")
print("/"*100)


normalized_std=normalized_scores.std(axis=0)
print(f"Standard deviation of each column after normalization:\n{{{normalized_std}}}")
print("/"*100)


print(f"Are the averages close to zero?\n{{{numpy.allclose(normalized_mean, 0, atol=1e-10)}}}")
print("/"*100)


print(f"Are the standard deviations close to 1?\n{{{numpy.allclose(normalized_std, 1, atol=1e-10)}}}")
print("/"*100)
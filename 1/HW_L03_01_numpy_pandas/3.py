import numpy as np


np.random.seed(101)
print("/"*100)


scores = np.random.randint(low=50, high=100, size=(15, 3))
print(f"scores:\n{{{scores}}}")
print("/"*100)


mask_above_95=scores>95
print(f"Boolean masking(95<scores):\n{{{mask_above_95}}}")
print("/"*100)


count_above_95=np.sum(mask_above_95)
print(f"Number of scores above 95:\n{{{count_above_95}}}")
print("/"*100)


high_performers_scores=scores[mask_above_95]
print(f"Scores above 95:\n{{{high_performers_scores}}}")
print("/"*100)


mask_test1_low=scores[:,0]<=70
print(f"Students whose first test score is <= 70:\n{{{mask_test1_low}}}")
print("/"*100)


test2_scores_low_test1=scores[mask_test1_low,1]
print(f"These students' second exam scores:\n{{{test2_scores_low_test1}}}")
print("/"*100)


mean_test2_low_test1=np.mean(test2_scores_low_test1)if len(test2_scores_low_test1)>0 else 0
print(f"The average scores of these students in the second test:\n{{{mean_test2_low_test1:.2f}}}")
print("/"*100)


student_means=scores.mean(axis=1)
print(f"Average scores of each student:\n{{{student_means}}}")
print("/"*100)


pass_fail=student_means>65
print(f"Accept/Reject Status (True=Accept, False=Reject):\n{{{pass_fail}}}")
print("/"*100)


num_pass=np.sum(pass_fail)
print(f"Number accepted:\n{{{num_pass}}} Student")
print("/"*100)


num_fail=len(pass_fail)-num_pass
print(f"Number of disqualifications:\n{{{num_fail}}} Student")
print("/"*100)


excellent_mask=(scores>=90).all(axis=1)
print(f"Mask of excellent students:\n{{{excellent_mask}}}")
print("/"*100)


if np.any(excellent_mask):
    excellent_students = scores[excellent_mask]
    print(f"Grades of outstanding students:\n{{{excellent_students}}}")
    print("/"*100)
else:
    print("There are no outstanding students (with all grades => 90)!")
    print("/"*100)


print(f"Total number of scores above 90:\n{{{np.sum(scores >= 90)}}}")
print("/"*100)


mask_above_85=scores>85
count_above_85_per_student=mask_above_85.sum(axis=1)
print(f"Number of scores above 85 for each student:\n{{{count_above_85_per_student}}}")
print("/"*100)


good_students_mask = count_above_85_per_student >= 2
good_students = scores[good_students_mask]
if len(good_students) > 0:
    print(f"Students with at least two scores above 85:\n{{{good_students}}}")
    print("/"*100)
else:
    print("There are no students with this condition!")
    print("/"*100)


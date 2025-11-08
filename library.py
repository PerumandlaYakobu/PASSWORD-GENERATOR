students_scores=[1,2,3,4,5,6,7,8,9,0,11,23,44]
total = sum(students_scores)
print(total)
max_score=100
for score in students_scores:
    if score < max_score:
        max_score = score

print(max_score)    
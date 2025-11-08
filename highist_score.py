studwent_score = [10,20,30,40,50,12,45,23,23,45,8,87,89,100,]
print(sum(studwent_score))
total_score= 0
for scores in studwent_score:
    total_score+=scores
    
print(total_score)
print(max(studwent_score))
maxs= 0


for i in studwent_score:
    if i>maxs:
        maxs = i
print(maxs)
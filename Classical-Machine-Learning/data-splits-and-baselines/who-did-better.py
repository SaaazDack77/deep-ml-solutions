def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    
 average = sum(class_scores) / len(class_scores)

 standard = 0

 for cs in class_scores:

    standard += (average - cs)**2
    spread  = (standard / len(class_scores))**0.5
 
 return (score - average) / spread

# Bu fonksiyon, bir öğrencinin notunun kendi sınıfı içinde ne kadar sıra dışı olduğunu ölçer.
# This function measures how unusual a student's score is within their own class.
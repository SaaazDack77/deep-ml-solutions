def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    s = sorted(salaries)
    
    if len(s) % 2 ==1:

       return s[len(s)//2]

    else:
        
        return (s[len(s)//2] + s[len(s)//2 -1]) / 2
    
# Bu fonksiyon, verilen maaş listesindeki ortanca (medyan) değeri bularak odadaki tipik bir kişinin maaşını döndürür.
# This function finds the median value in a given list of salaries and returns the salary of a typical person in the room.
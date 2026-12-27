def wobble_of_average(spread, n):
    # spread: how much one person's answer wobbles, in points (a standard deviation)
    # n: how many people the poll averages
    # return how much the poll's result wobbles
    
   wobbles = (spread) / (n**0.5 )

   return wobbles

# Bu fonksiyon, n kişilik bir örneklemin ortalamasının gerçek değerden ne kadar sapacağını (ortalamanın standart hatasını) hesaplar.
# This function calculates how much the average of a sample of n people wobbles from the true value (standard error of the mean).

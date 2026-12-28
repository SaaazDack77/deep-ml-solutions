def chance_first_on(roll, p):
    # roll: which roll it is, 1 for the first roll, 2 for the second, ...
    # p: the chance that one roll succeeds, e.g. 1/6 for a six on a die
    # return the chance that the first success comes on exactly this roll
    
    return ((1 - p)**(roll - 1)) * p

# Bu fonksiyon, her bir denemenin p olasılıkla başarılı olduğu durumda ilk başarının tam olarak roll sırasındaki denemede gelme olasılığını (geometrik olasılığı) hesaplar.
# This function calculates the probability that the first success occurs on exact trial number roll when each trial succeeds with probability p (geometric probability).
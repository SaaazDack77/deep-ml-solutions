def chance_of_heads(flips, heads, p):
    # flips: how many times the coin is flipped
    # heads: how many heads you want, exactly
    # p: the chance that one flip lands heads, e.g. 0.5 for a fair coin
    # return the chance of exactly that many heads
    
    combinations = 1
    for i in range(1, heads + 1):
        combinations = combinations * (flips - i + 1) // i
        
    return combinations * (p ** heads) * ((1 - p) ** (flips - heads))

# Bu fonksiyon, paranın toplam flips kez atılması durumunda tam olarak heads kadar yazı gelme olasılığını (binom olasılığını) hesaplar.
# This function calculates the probability of getting exact heads when flipping a coin flips times (binomial probability).
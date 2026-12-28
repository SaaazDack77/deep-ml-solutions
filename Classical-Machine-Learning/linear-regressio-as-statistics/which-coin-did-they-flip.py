def most_likely_coin(flips, coins):
    # flips: what the magician threw, in order: 1 = heads, 0 = tails (a list)
    # coins: each coin's chance of landing heads, e.g. [0.3, 0.9] (a list)
    # return the position in coins of the coin most likely to have thrown these flips, e.g. 0
    
    probs = [1.0] * len(coins)

    for flip in flips:
        for i, p in enumerate(coins):
            if flip == 1:
                probs[i] *= p
            else:
                probs[i] *= (1 - p)

        
        max_p = max(probs)
        if max_p > 0:
            probs = [prob / max_p for prob in probs]

    return probs.index(max(probs))

# Bu fonksiyon, dış kütüphane kullanmadan her atışta olasılıkları ölçekleyerek en olası madeni paranın indeksini döndürür.
# This function returns the index of the most likely coin by scaling probabilities step-by-step on each flip without external libraries.
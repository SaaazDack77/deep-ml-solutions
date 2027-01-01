import math

def surprise(heads, flips):
    # heads: how many of the flips came up heads
    # flips: how many times the coin was flipped
    # return 1 if a fair coin would do this easily, near 0 if it's very surprising
    
    total = 2 ** flips
    
    expected = flips / 2
    distance = abs(heads - expected)

    extreme_cases = 0
    
    for i in range(flips + 1):
        if abs(i - expected) >= distance:
            extreme_cases += math.comb(flips, i)
    
    return extreme_cases / total

# Bu fonksiyon, adil bir madeni parada elde edilen yazı sayısının beklenen ortalamadan sapmasına göre sonucun şaşırtıcılık olasılığını (iki yönlü p-değeri) döndürür.
# This function returns the surprise probability (two-sided p-value) of the observed number of heads based on its deviation from the expected average of a fair coin.
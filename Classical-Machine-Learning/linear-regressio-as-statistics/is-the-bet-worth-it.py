def fair_price(payouts, chances):
    # payouts: what each outcome pays, e.g. [100, 0]
    # chances: how likely each outcome is, e.g. [0.1, 0.9] (they add up to 1)
    # return what is fair to pay to play once
    
    total = 0

    for p , c in zip(payouts, chances):
        
        total += p * c 

    return total

# Bu fonksiyon, olası ödülleri gerçekleşme olasılıklarıyla çarparak bir oyunun beklenen değerini (adil fiyatını) hesaplar.
# This function calculates the expected value (fair price) of a game by multiplying each possible payout by its probability.
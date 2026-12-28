def bell_for_sum(dice, sides):
    # dice: how many dice are rolled and added up
    # sides: how many sides each die has, numbered 1 to sides
    # return [centre, width]: the mean of the total and its standard deviation
    
    centre = dice * (1 + sides) / 2

    width = ((dice * (((sides ** 2) - 1) / 12)) ** 0.5)

    return [centre, width]

# Bu fonksiyon, sides yüzlü dice adet adil zar atılıp sonuçlar toplandığında oluşan dağılımın ortalamasını (merkezini) ve standart sapmasını (genişliğini) hesaplar.
# This function calculates the mean (centre) and standard deviation (width) of the sum when rolling dice fair dice with sides sides.

def encode(color, all_colors):
    # color: one of all_colors, e.g. "green"
    # all_colors: every color there is, e.g. ["red", "green", "blue"]
    # return a list of numbers for this color
    
    kod_listesi = len(all_colors) * [0]

    sira = all_colors.index(color)

    kod_listesi[sira] = 1
    
    return kod_listesi

# Bu fonksiyon, bir rengi yapay zeka modellerinin anlayabileceği, birbirine üstünlüğü olmayan bir sayı listesine (one-hot vektörüne) dönüştürür.
# This function converts a color into a list of numbers (one-hot vector) that AI models can understand without implying any order or ranking.
    
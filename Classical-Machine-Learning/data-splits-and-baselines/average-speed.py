def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip

    ort = len(speeds) / sum(1 / s for s in speeds)

    return ort

#Bu fonksiyon, eşit mesafeli etaplardan oluşan bir yolculuğun harmonik ortalamasını alarak tüm yolculuk için tek bir ortalama hız döndürür.
#This function calculates the harmonic mean of a trip made of equal-distance legs and returns a single average speed for the whole trip.
def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)

    miss = 0

    for f, a in zip(forecast, actual):
        miss += (f - a) ** 2

    return miss / len(forecast)

# 'forecast', tahmin edilen sıcaklıkları; 'actual', gerçekleşen sıcaklıkları temsil eder.
# Fonksiyon, her gün için tahmin ve gerçek sıcaklık arasındaki farkın karesini hesaplar
# ve bu değerlerin ortalamasını döndürür.

# In this problem, 'forecast' represents the predicted temperatures, and 'actual' represents the real temperatures.
# The function calculates the squared difference for each day and returns the average of these values (MSE).
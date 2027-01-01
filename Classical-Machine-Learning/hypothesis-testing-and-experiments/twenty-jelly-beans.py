def threshold(tests, overall):
    # tests: how many separate tests you run
    # overall: the chance of ANY false alarm you can live with, e.g. 0.05
    # return the threshold to use for each test
    
    return 1 - (1 - overall) ** (1 / tests)

# Bu fonksiyon, yapılan çoklu testlerde toplam yanlış alarm olasılığını (overall) istenen seviyede tutmak için her bir testte kullanılması gereken eşik değerini döndürür.
# This function returns the threshold to use for each individual test to keep the overall probability of any false alarm across all tests at the desired level.
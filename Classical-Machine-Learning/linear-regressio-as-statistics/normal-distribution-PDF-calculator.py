import math

def normal_pdf(x, mean, std_dev):
    """
    Calculate the probability density function (PDF) of the normal distribution.
    :param x: The value at which the PDF is evaluated.
    :param mean: The mean (μ) of the distribution.
    :param std_dev: The standard deviation (σ) of the distribution.
    """
    z = (x - mean) / std_dev
    
    val = (1 / (std_dev * math.sqrt(2 * math.pi))) * math.exp((z**2) * -0.5)
 
    return round(val,5)

# Bu fonksiyon, verilen bir değerin belirli bir ortalama ve standart sapmaya sahip normal dağılımdaki olasılık yoğunluğunu (PDF) hesaplar.
# This function calculates the probability density (PDF) of a given value within a normal distribution defined by a specific mean and standard deviation.

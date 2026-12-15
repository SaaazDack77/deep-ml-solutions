import numpy as np

def random_split(data: np.ndarray, train_frac: float, validation_frac: float, seed: int = 123) -> list:
    """
    Randomly split a dataset into train, validation, and test subsets.
    """
    
    n = len(data)

    indeks = np.random.default_rng(seed).permutation(n)

    shuffled_data = data[indeks]

    train_end = int(n * train_frac)

    validation_end = train_end + int(n * validation_frac)

    train = shuffled_data[:train_end]

    validation = shuffled_data[train_end:validation_end]

    test = shuffled_data[validation_end:]
     
    return [train, validation, test]

# Bu fonksiyon, verilen veri setini rastgele karıştırıp belirtilen oranlara göre eğitim, doğrulama ve test alt kümelerine böler.
# This function randomly shuffles the given dataset and splits it into training, validation, and test subsets based on specified fractions.
# Suffle after slicing important

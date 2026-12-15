import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray): # type: ignore
    
    mean = np.mean(data, axis=0)
    std = np.std(data, axis=0)
    min_val = np.min(data, axis=0)
    max_val = np.max(data, axis=0)

    standard = ((data - mean) / std)
    normal = (data - min_val) / (max_val - min_val)

    standardized_data = np.round(standard, 4)
    normalized_data = np.round(normal, 4)
    
    return standardized_data, normalized_data

# Bu fonksiyon, verilen veri setindeki özellikleri sütun bazında hem standardizasyon hem de min-max normalizasyon yöntemleriyle ölçeklendirerek 4 ondalık basamağa yuvarlanmış iki ayrı dizi döndürür.
# This function scales the features in the given dataset column-wise using both standardization and min-max normalization, returning two separate arrays rounded to 4 decimal places.
def step(position, slope, step_size):
    # position: where you stand, a number on a line
    # slope: how steeply the ground rises to the right here
    # step_size: how bold your steps are
    # return where your next step should land

    return position - (slope*step_size)

# 'position', sayı doğrusu üzerindeki mevcut konumunuzu; 'slope', bulunduğunuz yerdeki eğimi; 'step_size', adım boyutunuzu temsil eder.
# Fonksiyon, tepenin en altına inmek için eğimin tersi yönünde bir adım atar
# ve bir sonraki adımınızın ineceği yeni konumu döndürür (Gradient Descent).

# In this problem, 'position' represents your current spot on a line, 'slope' represents the steepness, and 'step_size' represents how bold your steps are.
# The function takes a step in the opposite direction of the slope to walk downhill
# and returns where your next step should land (Gradient Descent).
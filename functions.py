import random
from math import e
from config import *

mult = lambda a, b: a * b

Sigmoid = lambda x: 1 / (1 + e**(-x))

ACTIVATION_FUNCTION = {
    "Sigmoid": Sigmoid
}[NN_ACTIVATION_FUNCTION]

def compute_layer(
    INPUT_V: list[int],
    WEIGHTS_M: list[list[int]],
    BIAS_V: list[int]
    ) -> list[int]:

    OUTPUT_V = []
    
    for WEIGHTS_V, BIAS in zip(WEIGHTS_M, BIAS_V):
        
        NEURON = 0
        
        for INPUT, WEIGHT in zip(INPUT_V, WEIGHTS_V):
            NEURON += mult(INPUT, WEIGHT)
        NEURON += BIAS
        
        OUTPUT_V.append(
            ACTIVATION_FUNCTION(NEURON)
        )
    
    return OUTPUT_V

def maybe_mutate(val):
    if random.random() < MUTATION_RATE:
        return val + random.uniform(-MUTATION_RANGE, MUTATION_RANGE)
    return val


def calculate_color(distance):
    koef = (1 - 1/(distance/100+1))
    return (int(255 * (1-koef)), int(255 * koef), 0)



if __name__ == '__main__':
    print(f'{mult(2, 5)=}') # 10 is expected
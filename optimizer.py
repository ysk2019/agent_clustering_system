
import random
from strategy import generate_strategy

def optimize_strategy(strategy, score):
    # simple adaptive optimization
    if score < 0.3:
        # explore new algorithm
        return generate_strategy()
    else:
        # exploit: tweak parameters
        new_strategy = generate_strategy()
        return new_strategy

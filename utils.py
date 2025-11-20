from random import random

def random_emission_factor():
    return round((random() * 10.0) % 3.0, 2)
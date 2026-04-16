#Date: 2026\04\14
#Madhushan Sureshmaniyam

import numpy as np
import matplotlib.pyplot as plt

def wav_velocity(frequency, wavelength):
    v = frequency * wavelength
    return v

for f in range(100, 110):
    frequency = np.pi * f
    wavelength = 200 * pow(10, -9)
    print(f"The velocity: {wav_velocity(frequency, wavelength)} m/s")


import numpy as np
from numpy import log10

def getConfig(N=None, AP=None, C=None, A=None, S=None):
    print('Get Configuration')
    
    class temp:
        NoN = N
        NoC = C
        NoAP = AP
        simA = A
        segAP = C
        segN = C + AP
        simComm = 350
        simCommE = 100
        simDS = S
        simTranPow = np.array([2.2, 10 * log10(2.2) + 30])
        simB = 5 * pow(10, 6)
        simNoise = 100 ##it was -100
        lSpeed = 299792458
        p = 0.02777
        r = 0.25
        ps = 2312
    
    Config = temp()
    return Config

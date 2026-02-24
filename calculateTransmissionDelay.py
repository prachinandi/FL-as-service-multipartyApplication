import numpy as np
from scipy.stats import norm
from numpy import log10

def calculateTransmissionDelay(Node = None,Config = None,D = None): 
    temp = Node
    d = temp['apD']
    txd = []
    pl = (140.7 + norm.pdf(1,0,8)) + (log10(d / 1000) * 36.7)
    r = Config.simB * np.log10(1 + ((Config.simTranPow ** 2 - pl) / (Config.simNoise)))
    for i in range(len(temp['apDC'])):
        prd = np.float64(D) * np.float64(temp['apDC'][i]) / np.float64(Config.lSpeed)
        for j in range(len(r)):
            txd.append((D / r[j]) + prd)
    return txd



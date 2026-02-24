import numpy as np
    
def packetLoss(Config = None,pktsize = None, leo = 1):
    print(leo)
    s = pktsize
    packet = 0
    g = 1
    i = 1
    while i <= s:

        if g == 1:
            g = np.random.rand(1) > Config.p
        else:
            packet = packet + 1
            g = np.random.rand(1) > (1 - Config.r)
        i = i + 1

    
    pl = packet
    return pl
    

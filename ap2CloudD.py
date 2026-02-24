import numpy as np
    
def ap2CloudD(E = None,C = None,G = None,Config = None): 
    print('    Calculate distance to C for AP')
    temp = E
    for i in np.arange(1,Config.NoN+1).reshape(-1):
        __,dst = shortestpath(G,temp(i).apID,C.memID)
        temp(i).apDC = dst
    
    node = temp
    return node
    

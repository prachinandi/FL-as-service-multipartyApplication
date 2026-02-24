import numpy as np
def getAP(Config=None): 
    print('    Configure AP')
    temp = []
    for i in (np.arange(1, Config.NoAP+1) + Config.segAP):
        t = {'id': i,
             'x': np.random.uniform(0, Config.simA, size=(1, 1)),
             'y': np.random.uniform(0, Config.simA, size=(1, 1)),
             'comm': Config.simComm,
             'memID': [],
             'memD': []}
        temp = np.append(temp, t)
    
    Node = temp
    return Node


import numpy as np

def getEdge(Config=None):
    print('    Configure Edge')
    temp = []
    for i in (np.arange(1, Config.NoN+1) + Config.segN.reshape(-1)):
        t = {'id': i,
             'x': np.random.uniform(0, Config.simA, size=(1, 1)),
             'y': np.random.uniform(0, Config.simA, size=(1, 1)),
             'comm': Config.simComm,
             'apID': [],
             'apD': [],
             'apDC': [],
             'TD': [],
             'TE': [],
             'PK': [],
             'TD1': [],
             'TE1': [],
             'PK1': [],
             'TD2': [],
             'TE2': [],
             'PK2': [],}
        temp = np.append(temp, t)
    
    Node = temp
    return Node

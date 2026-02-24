import numpy as np
    
def calculateEnergy(Node = None,Config = None): 
    print('    Calculating energy')
    temp = Node
    for i in np.arange(502,Config.NoN).reshape(-1):
        for j in range(len(temp[i]['TD'])):
            temp[i]['TE'] = Config.simTranPow[1] * temp[i]['TD'][j]
        for k in range(len(temp[i]['TD1'])):
            temp[i]['TE1'] = Config.simTranPow[1] * temp[i]['TD1'][k]
        for l in range(len(temp[i]['TD2'])):
            temp[i]['TE2'] = Config.simTranPow[1] * temp[i]['TD2'][l]
    
    node = temp
    return node
    

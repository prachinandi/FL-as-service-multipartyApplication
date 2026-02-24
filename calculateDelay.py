import numpy as np
from calculateTransmissionDelay import calculateTransmissionDelay
    
def calculateDelay(Node = None,Config = None): 
    print('    Calculating delay')
    temp = Node['E']
    for i in np.arange(502,Config.NoN).reshape(-1):
        c = 1
        if (np.random.rand() < 0.5):
            c = - 1
        temp[i]['TD'] = calculateTransmissionDelay(temp[i],Config,(Config.simDS - 64) * pow(2,20) * 8)
        temp[i]['TD1'] = calculateTransmissionDelay(temp[i],Config,Config.simDS * pow(2,20) * 8)
        for j in range(len(temp[i]['TD1'])):
            temp[i]['TD2'].append(temp[i]['TD1'][j] * float((1 + (c * np.random.rand()))))
    
    node = temp
    return node
    

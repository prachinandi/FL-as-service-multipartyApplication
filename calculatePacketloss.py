import numpy as np
from packetLoss import packetLoss
    
def calculatePacketloss(Node = None,Config = None): 
    print('    Calculating Packet Loss')
    leo = 1
    temp = Node
    for i in np.arange(502,Config.NoN).reshape(-1):
        c = 1
        if np.random.rand() < 0.5:
            c = - 1
        #         disp(['    PL for Node-',num2str(i)])
        leo = leo + 1
        temp[i]['PK'] = packetLoss(Config,np.ceil((Config.simDS - 64) * pow(2,20) / Config.ps), leo)
        temp[i]['PK1'] = packetLoss(Config,np.ceil((Config.simDS) * pow(2,20) / Config.ps), leo)
        temp[i]['PK2'] = temp[i]['PK1'] * (1 + (c * np.random.rand()))
    
    node = temp
    return node

import numpy as np
from associate import associate
    
def associateEdge(Config = None,Node = None): 
    print('    Associate Edge')
    AP = Node['AP']
    for i in np.arange(502,Config.NoN).reshape(-1):
        temp = Node['E'][i]
        D = associate(temp,AP)
        d = np.amin(D)
        j = np.argmin(D)
        temp['apD'] = d
        temp['apID'] = AP[j]['id']
        Node['E'][i] = temp
        
    node = Node
    return node

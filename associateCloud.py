import numpy as np
from associate import associate
    
def associateCloud(Config = None,Node = None): 
    print('    Associate Cloud')
    temp = Node['C']
    AP = Node['AP']
    D = associate(temp,AP)
    d = np.amin(D)
    i = np.argmin(D)
    temp['memID'] = AP[i]['id']
    temp['memD'] = d
    Node['C'] = temp
    node = Node
    return node
    

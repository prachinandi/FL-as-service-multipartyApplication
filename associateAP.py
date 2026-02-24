import numpy as np
from associate import associate

def associateAP(Config=None, Node=None):
    print('    Associate AP')
    AP = Node['AP']
    for i in np.arange(1, Config.NoAP + 1).reshape(-1):
        if i < len(Node['AP']):
            temp = Node['AP'][i]
            D = associate(temp, AP)
            j = np.where(D < temp['comm'])
            temp['memD'] = D[j]
            temp['memID'] = np.array([AP[k]['id'] for k in j[0]])
            Node['AP'][i] = temp

    node = Node
    return node

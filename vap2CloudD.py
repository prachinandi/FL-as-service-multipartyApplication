import numpy as np
import networkx as nx
    
def vap2CloudD(E=None, C=None, G=None, Config=None):
    print('    Calculate distance to C for VAP')
    temp = E
    for i in np.arange(502, Config.NoN):
        dst = nx.shortest_path(G, temp[i]['apID'], C['memID'])
        temp[i]['apDC'] = dst

    node = temp
    return node

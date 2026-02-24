import numpy as np
import networkx as nx

def getGraph(Config=None, Node=None):
    temp = Node
    s = []
    t = []
    w = []
    for i in np.arange(2, Config.NoAP - 1).reshape(-1):
        l = len(temp[i]['memID'])
        s.append(np.multiply(np.ones((1, l)), temp[i]['id']))
        t.append(temp[i]['memID'])
        w.append(temp[i]['memD'])

    ## print(s)

    s = np.concatenate(s, axis=1)
    t = np.concatenate(t, axis=0)
    w = np.concatenate(w, axis=0)

    G = nx.Graph()
    for i in range(len(s[0])):
        G.add_edge(int(s[0][i]), int(t[i]), weight=float(w[i]))

    return G

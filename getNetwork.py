from vap2CloudD import vap2CloudD
from getGraph import getGraph

def getNetwork(Config=None, Node=None):
    print('Get Network')
    temp = Node
    C = temp['C']
    G = getGraph(Config, temp['AP'])
    temp['E'] = vap2CloudD(temp['E'], C, G, Config)
    temp['G'] = G
    node = temp

    return node

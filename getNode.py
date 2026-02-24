from getCloud import getCloud
from getAP import getAP
from getEdge import getEdge

def getNode(Config=None):
    print('Get Nodes')
    Cloud = getCloud(Config)
    AP = getAP(Config)
    Edge = getEdge(Config)
    Node = {'C': Cloud, 'AP': AP, 'E': Edge} 
    return Node

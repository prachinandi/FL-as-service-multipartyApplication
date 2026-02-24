from associateCloud import associateCloud
from associateAP import associateAP
from associateEdge import associateEdge

def connectNodes(Config = None,Node = None): 
    print('Get network')
    temp = Node
    temp = associateCloud(Config,temp)
    temp = associateAP(Config,temp)
    temp = associateEdge(Config,temp)
    node = temp
    return node
    

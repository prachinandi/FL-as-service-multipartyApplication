import numpy as np
import gc

from getConfig import getConfig
from getNode import getNode
from connectNodes import connectNodes
from getNetwork import getNetwork
from calculateDelay import calculateDelay
from calculateEnergy import calculateEnergy
from calculatePacketloss import calculatePacketloss
from analysis import analysis

N = 1000
C = 1
AP = 500
S = 200

A = 1000

D = []
E = []
PK = []
for N in np.arange(1000,3000+1000,1000).reshape(-1):
    for AP in np.arange(500,1500+500,500).reshape(-1):
        for S in np.arange(100,300+100,100).reshape(-1):
            print(np.array([N,AP,S]))
            Config = getConfig(N,AP,C,A,S)
            Node = getNode(Config)
            Node = connectNodes(Config,Node)
            Node = getNetwork(Config,Node)
            Node = calculateDelay(Node,Config)
            Node = calculateEnergy(Node,Config)
            Node = calculatePacketloss(Node,Config)
            d,e,pk = analysis(Config,N,AP,S,Node)
            D = np.append([D],[d])
            E = np.append([E],[e])
            PK = np.append([PK],[pk])

np.savetxt('Data/Del.csv', D, delimiter=',')
np.savetxt('Data/Eng.csv', E, delimiter=',')
np.savetxt('Data/PCK.csv', PK, delimiter=',')

gc.collect()

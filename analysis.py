import numpy as np
from confidanceInterval import confidanceInterval
    
def analysis(Config = None,N = None,AP = None,S = None,Node = None): 
    print('Analysing')
    D = []
    D1 = []
    D2 = []
    E = []
    E1 = []
    E2 = []
    P = []
    P1 = []
    P2 = []
    d = []
    e = []
    pk = []
    for i in np.arange(502,Config.NoN).reshape(-1):
        D.append(confidanceInterval(np.array([Node[i]['TD']])))
        D1.append(confidanceInterval(np.array([Node[i]['TD1']])))
        D2.append(confidanceInterval(np.array([Node[i]['TD2']])))
        E.append(confidanceInterval(np.array([Node[i]['TE']])))
        E1.append(confidanceInterval(np.array([Node[i]['TE1']])))
        E2.append(confidanceInterval(np.array([Node[i]['TE2']])))
        P.append(confidanceInterval(np.array([Node[i]['PK']])))
        P1.append(confidanceInterval(np.array([Node[i]['PK1']])))
        P2.append(confidanceInterval(np.array([Node[i]['PK2']])))

    d = np.append([N,AP,S],[np.array(D), np.array(D1), np.array(D2)])
    e = np.append([N,AP,S],[np.array(E), np.array(E1), np.array(E2)])
    pk = np.append([N,AP,S],[np.array(P), np.array(P1), np.array(P2)])
    return d,e,pk
    

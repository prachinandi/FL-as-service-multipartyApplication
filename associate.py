import numpy as np

def associate(temp=None, AP=None):
    d = []
    for i in range(len(AP)):
        tx = float(AP[i]['x']) - float(temp['x'])
        ty = float(AP[i]['y']) - float(temp['y'])
        d.append(np.sqrt(tx**2 + ty**2))

    d = np.array(d)
    return d

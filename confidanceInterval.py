import numpy as np
    
def confidanceInterval(data = None): 
    m = np.mean(data)
    s = np.std(data)
    n = len(data)
    c = 1.96 * s / np.sqrt(n)
    ci = np.array([m, m - c, m + c])
    return ci
    
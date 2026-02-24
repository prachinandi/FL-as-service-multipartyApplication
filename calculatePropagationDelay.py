import numpy as np
    
def calculatePropagationDelay(Node = None,Config = None): 
    print('Calculating Propagation Delay')
    temp = Node
    prd = np.multiply((Config.simDS / temp.vapIDC),temp.vapDC) / Config.lSpeed
    return prd
    

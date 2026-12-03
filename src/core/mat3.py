import numpy as np

def get_identity():
    return np.array([   [1,0,0],
                        [0,1,0],
                        [0,0,1]     ])
    
def translate(tx, ty):
    return np.array([   [1,0,tx],
                        [0,1,ty],
                        [0,0, 1]    ])
def scale(sx, sy):
    return np.array([   [sx,0 ,0],
                        [0 ,sy,0],
                        [0 ,0 ,1]   ])

def multiply(A, B):
    return A @ B

def apply(M, x, y):
    # This function calculates where the point went
    m_multiplied = M @ [x,y,1]
    return np.array([m_multiplied[0], m_multiplied[1]]) # returns an array
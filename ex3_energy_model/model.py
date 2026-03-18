from numpy import array,any,sum
def energy(density):
    density=array(density)
    if density.dtype.kind!="i" and len(density)>0:
        raise TypeError("Density must be integer")
    if any(density<0):
        raise ValueError("Density must greater than 0")
    if density.ndim !=1:
        raise ValueError("Density must be 1_dimention")
    return sum(density*(density-1))
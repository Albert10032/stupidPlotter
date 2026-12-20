#!/usr/bin/python3

import math
import cmath
import colorsys


scale = 3
ratio = 16/10
height = 10 * scale
width = math.floor(2 * ratio * height)



def screentocomplex(xpos,ypos,width,height,a0,a1,b0,b1):
    tx = xpos / width
    ty = ypos / height

    a = a0 * (1-tx) + a1 * tx
    b = b0 * (1-ty) + b1 * ty

    return complex(a,b) 

def F(z):
    return z

def complextocolour(z,s=1):
    cols = (255,255,255)
    if cmath.isinf(z) == True:
        return cols
    R = abs(z)
    phi = cmath.phase(z)

    (rt,gt,bt) = colorsys.hls_to_rgb(phi,R**2 / (R**2 + s),1)
    r = math.floor(rt * 255)
    g = math.floor(gt * 255)
    b = math.floor(bt * 255)
    cols = (r,g,b)
    return cols


def main():
    for y in range(1,height + 1):
        for x in range(1,width + 1):
            z = screentocomplex(x,y,width,height,-5,5,-2.5,2.5)
            w = F(z)
            cols = complextocolour(w,s=5)

            r = cols[0]
            g = cols[1]
            b = cols[2]

            print(f"\033[38;2;{r};{g};{b}m█",end="")
        print("\033[0m")

if __name__ == "__main__":
    main()

"""measure_boxplot.py - pixel rows of the dark lines in the box plot of P2, Fig 5F (medians of both isogenic pairs)"""
from PIL import Image
import numpy as np
im=Image.open("files/PMC12447338/gr5.jpg").convert("RGB"); W,H=im.size; a=np.asarray(im).astype(int); g=a.sum(2)/3
for xx in list(range(552,612,6))+list(range(612,731,4)):
    rows=[y for y in range(500,618) if g[y,xx]<110]
    if rows: print(xx,rows[:16])

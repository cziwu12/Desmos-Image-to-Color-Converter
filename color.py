import tkinter as tk
from tkinter import filedialog
import cv2 as cv
import numpy as np
from PIL import Image 

path = filedialog.askopenfilename(filetypes=[
            ("Raster images", "*.jpg *.jpeg *.png *.webp *.gif *.bmp *.tif *.tiff"), ("All files", "*.*")])

img = cv.imread(path)
Z = img.reshape(-1, 3)

'''
ar = np.unique(Z, axis=0)
print(ar)

np.savetxt("ar_output.txt", ar)
'''

Z =  np.float32(Z)

criteria = (cv.TERM_CRITERIA_EPS + cv.TERM_CRITERIA_MAX_ITER, 10, 1.0)
K = 25
ret,label,center=cv.kmeans(Z,K,None,criteria,10,cv.KMEANS_PP_CENTERS)

center = np.uint8(center)
res = center[label.flatten()]
res2 = res.reshape((img.shape))
 
cv.imwrite("output.png", res2)

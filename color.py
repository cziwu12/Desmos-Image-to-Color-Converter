import tkinter as tk
from tkinter import filedialog
import cv2 as cv
import numpy as np
import time

path = filedialog.askopenfilename(filetypes=[
            ("Raster images", "*.jpg *.jpeg *.png *.webp *.gif *.bmp *.tif *.tiff"), ("All files", "*.*")])

img = cv.imread(path)
img_Y, img_X = img.shape[:2]

Z = img.reshape(-1, 3)
Z =  np.float32(Z)

criteria = (cv.TERM_CRITERIA_EPS + cv.TERM_CRITERIA_MAX_ITER, 10, 1.0)
K = 40
ret,label,center=cv.kmeans(Z,K,None,criteria,10,cv.KMEANS_PP_CENTERS)

center = np.uint8(center)
res = center[label.flatten()]
res2 = res.reshape((img.shape))
 
cv.imwrite("output.png", res2)

label = label.reshape(img_Y, img_X)
np.savetxt("labels.txt", label, fmt="%i", delimiter=",", newline="\n")

'''
start = time.perf_counter()

for i in range(K):
    mask = label == i
    mask = np.uint8(mask)[:, :, np.newaxis] * center[i]
    #cv.imwrite(f"result{i}.png", mask)

end = time.perf_counter()
print(f"Elapsed time: {end - start:.6f} seconds")
'''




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

ar = np.unique(Z, axis=0)
print(f"ar: {ar}")
print(len(ar))
print(ar.shape)

np.savetxt("ar_output.txt", ar, fmt="%i")

ar = ar[np.newaxis, :, :]
cielab = cv.cvtColor(ar, cv.COLOR_BGR2Lab)
print(cielab)





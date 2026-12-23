import tkinter as tk
from tkinter import filedialog
import cv2 as cv
import numpy as np
import math
import matplotlib.pyplot as plt

path = filedialog.askopenfilename(filetypes=[
            ("Raster images", "*.jpg *.jpeg *.png *.webp *.gif *.bmp *.tif *.tiff"), ("All files", "*.*")])

img = cv.imread(path)
img_Y, img_X = img.shape[:2]

Z = img.reshape(-1, 3)

bgr, bgr_counts = np.unique(Z, axis=0, return_counts=True)
bgr = bgr[np.newaxis, :, :]
rgb = (cv.cvtColor(bgr, cv.COLOR_BGR2RGB)[0, :, :])/255.0
print(bgr_counts)

cielab = cv.cvtColor(bgr, cv.COLOR_BGR2Lab)
#cielab, cielab_counts = np.unique(cielab, axis=1, return_counts=True)
cielab = cielab[0, :, :, np.newaxis].astype(np.float32)

cielab[:, 0, :] *= 100/255
cielab[:, 1, :] -= 128
cielab[:, 2, :] -= 128

#print(cielab)

'''
cielab_ShtF1 = np.roll(cielab, 1, axis=0)

deltaE76_result = []

for i in range(len(cielab)):
    deltaE76 = math.sqrt((cielab_ShtF1[i][0][0]-cielab[i][0][0])**2
                         +(cielab_ShtF1[i][1][0]-cielab[i][1][0])**2
                         +(cielab_ShtF1[i][2][0]-cielab[i][2][0])**2)
    deltaE76_result.append(deltaE76)

#print(deltaE76_result)
'''
fig = plt.figure()
ax = fig.add_subplot(projection='3d')

L = cielab[:, 0:1, :][:, 0, 0]
a = cielab[:, 1:2, :][:, 0, 0]
b = cielab[:, 2:3, :][:, 0, 0]

frequencies = []

for x in bgr_counts:
    t = ((x - np.min(bgr_counts)) / (np.max(bgr_counts) - np.min(bgr_counts)))
    y = 1 + t*(5000-1)
    frequencies.append(y)

frequencies = np.array(frequencies)

ax.scatter(L, a, b, color=rgb, s=bgr_counts)

plt.show()
print(frequencies)
print(np.max(frequencies))

mask = frequencies >= 10
frequencies = frequencies[mask]
np.savetxt("aff.txt", frequencies, fmt="%i", delimiter=",", newline="\n")




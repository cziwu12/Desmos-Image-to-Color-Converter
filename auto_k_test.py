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
#print(bgr_counts)

cielab = cv.cvtColor(bgr, cv.COLOR_BGR2Lab)
#cielab, cielab_counts = np.unique(cielab, axis=1, return_counts=True)
cielab = cielab[0, :, :, np.newaxis].astype(np.float32)

cielab[:, 0, :] *= 100/255
cielab[:, 1, :] -= 128
cielab[:, 2, :] -= 128

L = cielab[:, 0:1, :][:, 0, 0]
a = cielab[:, 1:2, :][:, 0, 0]
b = cielab[:, 2:3, :][:, 0, 0]

h = np.atan2(b, a)
C = np.hypot(a, b)

pos_h = h % (2 * np.pi)

print(pos_h)
print(C)

hue_bin = np.array([0.0, 0.7854, 1.5708, 2.3562, 3.1416, 3.9270, 4.7124, 5.4978])
light_bin = np.array([0.0, 33.33, 66.66, 100.0])

hue_ind = np.digitize(pos_h, hue_bin)
light_ind = np.digitize(L, light_bin)

print(hue_ind)
print(light_ind)

fig = plt.figure()
ax = fig.add_subplot(projection='polar')
ax.scatter(pos_h, C, color=rgb)
plt.show()


'''
frequencies = []
min = np.min(bgr_counts)
max = np.max(bgr_counts)

if min == max:
    max += 1

for x in bgr_counts:
    t = ((x - min) / (max - min))
    y = 1 + t*(5000-1)
    frequencies.append(y)

frequencies = np.array(frequencies)



#fig = plt.figure()
#ax = fig.add_subplot(projection='3d')
#ax.scatter(L, a, b, color=rgb, s=frequencies)
#plt.show()

print(frequencies.astype(np.uint16))

mask = frequencies >= 500
frequencies = frequencies[mask]
np.savetxt("aff.txt", frequencies, fmt="%i", delimiter=",", newline=" ")

bgr_counts = bgr_counts[mask]
np.savetxt("fwe.txt", bgr_counts, fmt="%i", delimiter=",", newline=" ")



'''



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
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

cielab = cv.cvtColor(bgr, cv.COLOR_BGR2LAB)
#cielab, cielab_counts = np.unique(cielab, axis=1, return_counts=True)
cielab = cielab[0, :, :, np.newaxis].astype(np.float32)

cielab[:, 0, :] *= 100/255
cielab[:, 1, :] -= 128
cielab[:, 2, :] -= 128

L = cielab[:, 0:1, :][:, 0, 0]
a = cielab[:, 1:2, :][:, 0, 0]
b = cielab[:, 2:3, :][:, 0, 0]

cielch = np.column_stack((L, np.hypot(a, b), np.atan2(b, a)))

light_bin = np.array([0.0, 33.33, 66.66, 100.0])
hue_bin = np.array([0.0, 0.7854, 1.5708, 2.3562, 3.1416, 3.9270, 4.7124, 5.4978, 6.28319])
chroma_bin = np.array([0.0, 15.0, np.inf])

light_ind = np.digitize(cielch[:, 0:1], light_bin)[:, 0]

light_bin_data = [cielch[light_ind == i] for i in range(1, len(light_bin))]
L_bin = np.array(light_bin_data[0])
G_bin = np.array(light_bin_data[1])
D_bin = np.array(light_bin_data[2])

hue_bin_data = []
chroma_bin_data = []

for light_bin_data_i in light_bin_data:
    light_bin_data_i = np.array(light_bin_data_i)

    hue_ind = np.digitize(light_bin_data_i[:, 2:3], hue_bin)[:, 0]
    hue_bin_data_arr = [light_bin_data_i[hue_ind == u] for u in range(1, len(hue_bin))]
    hue_bin_data.append(hue_bin_data_arr)
print(hue_bin_data)

for i_hue_bin_data in hue_bin_data:
    print(i_hue_bin_data)
    for ii_hue_bin_data in i_hue_bin_data:
        if ii_hue_bin_data.size == 0:
            continue
        ii_hue_bin_data = np.array(ii_hue_bin_data)

        chroma_ind = np.digitize(ii_hue_bin_data[:, 1:2], chroma_bin)[:, 0]
        print(chroma_ind)
        print(ii_hue_bin_data)
        chroma_bin_data_arr = [ii_hue_bin_data[hue_ind == o] for o in range(1, len(chroma_bin))]
        chroma_bin_data.append(chroma_bin_data_arr)
        print(chroma_bin_data)

'''
light_bin = np.array([0.0, 33.33, 66.66, 100.0])
chroma_bin = np.array([0.0, 15.0, np.inf])
hue_bin = np.array([0.0, 0.7854, 1.5708, 2.3562, 3.1416, 3.9270, 4.7124, 5.4978, 6.28319])

light_ind = np.digitize(cielab[:, 0:1, :], light_bin)
hue_bin

L = cielab[:, 0:1, :][:, 0, 0]
a = cielab[:, 1:2, :][:, 0, 0]
b = cielab[:, 2:3, :][:, 0, 0]

h = np.atan2(b, a)
C = np.hypot(a, b)

pos_h = h % (2 * np.pi)

print(pos_h)
print(C)

hue_bin = np.array([0.0, 0.7854, 1.5708, 2.3562, 3.1416, 3.9270, 4.7124, 5.4978, 6.28319])
light_bin = np.array([0.0, 33.33, 66.66, 100.0])

hue_ind = np.digitize(pos_h, hue_bin)
light_ind = np.digitize(L, light_bin)

print(hue_ind)
print(light_ind)

hue_count = np.bincount(hue_ind)
hue_count = np.delete(hue_count, 0)
print(hue_count)

hue_pixel_shares = np.array([])
total_pixels = img_X * img_Y
for Hcount in hue_count:
    print(Hcount)
    if Hcount == 0:
        hue_pixel_shares = np.append(hue_pixel_shares, 0) 
        continue
    pixel_share = (Hcount / total_pixels) * 100
    hue_pixel_shares = np.append(hue_pixel_shares, pixel_share) 

print(hue_pixel_shares)   



fig = plt.figure()
ax = fig.add_subplot(projection='polar')
ax.scatter(pos_h, C, color=rgb)
plt.show()
'''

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
'''
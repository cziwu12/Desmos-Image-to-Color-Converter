from tkinter import filedialog
import cv2 as cv
import numpy as np

path = filedialog.askopenfilename(filetypes=[
            ("Raster images", "*.jpg *.jpeg *.png *.webp *.gif *.bmp *.tif *.tiff"), ("All files", "*.*")])

img = cv.imread(path)
img_Y, img_X = img.shape[:2]

Z = img.reshape(-1, 3)

bgr, bgr_counts = np.unique(Z, axis=0, return_counts=True)
bgr = bgr[np.newaxis, :, :]

bgr = bgr.astype(np.float32) / 255.0
cielab = cv.cvtColor(bgr, cv.COLOR_BGR2LAB)
cielab = cielab[0, :, :]

L = cielab[:, 0]
a = cielab[:, 1]
b = cielab[:, 2]

cielch = np.column_stack((L, np.hypot(a, b), (np.atan2(b, a) % (2 * np.pi))))
np.savetxt("cielch.txt", cielch)

light_bin = np.array([0.0, 33.33, 66.66, 101.0])
hue_bin = np.array([0.0, 0.7854, 1.5708, 2.3562, 3.1416, 3.9270, 4.7124, 5.4978, 6.28319])
chroma_bin = np.array([0.0, 15.0, np.inf])

light_ind = np.digitize(cielch[:, 0:1], light_bin)[:, 0]
light_bin_ind = [np.flatnonzero(light_ind == i) for i in range(1, len(light_bin))]

chroma_bin_ind = []
hue_bin_ind = []

for i_light_bin_ind in light_bin_ind:
    i_light_bin_ind_val = cielch[i_light_bin_ind]
    chroma_ind = np.digitize(i_light_bin_ind_val[:, 1:2], chroma_bin)
    chroma_bin_ind_arr = [i_light_bin_ind[np.flatnonzero(chroma_ind == i)] for i in range(1, len(chroma_bin))]
    chroma_bin_ind.append(chroma_bin_ind_arr)

for i_chroma_bin_ind in chroma_bin_ind:
    for ii, ii_chroma_bin_ind in enumerate(i_chroma_bin_ind):
        if ii == 0:
            hue_bin_ind.append(ii_chroma_bin_ind)
            continue
        ii_chroma_bin_ind_val = cielch[ii_chroma_bin_ind]
        hue_ind = np.digitize(ii_chroma_bin_ind_val[:, 2:3], hue_bin)
        hue_bin_ind_arr = [ii_chroma_bin_ind[np.flatnonzero(hue_ind == i)] for i in range(1, len(hue_bin))]
        hue_bin_ind.append(hue_bin_ind_arr)



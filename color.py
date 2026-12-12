from PIL import Image 
import matplotlib.pyplot as plt

image = Image.open("john.jpg")

pixels = image.load()

x_colorTransPoints = []
y_colorTransPoints = []

for y in range(0, image.size[1]):
    color1 = pixels[0, y]
    for x in range(0, image.size[0]):
        color2 = pixels[x, y]
        if color2 != color1:
            x_colorTransPoints.append((x, image.size[1]-y))
        color1 = color2

for x in range(0, image.size[0]):
    color1 = pixels[x, 0]
    for y in range(0, image.size[1]):
        color2 = pixels[x, y]
        if color2 != color1:
            y_colorTransPoints.append((x, y))
        color1 = color2

'''
print(x_colorTransPoints)
print("\n")
print(y_colorTransPoints)
'''

Xxcords, Xycords = map(list, zip(*x_colorTransPoints))
Yxcords, Yycords = map(list, zip(*y_colorTransPoints))

#print(Xxcords, Xycords)
#print(Yxcords, Yycords)

plt.xlim(0, image.size[0])
plt.ylim(0, image.size[1])
plt.grid(True)
plt.scatter(Xxcords, Xycords, c=(1, 0, 0))
plt.scatter(Yxcords, Yycords, c=(0, 0, 1))
plt.show()




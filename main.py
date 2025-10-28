import cv2
import numpy as np

img = cv2.imread('input.jpg')
h, w = img.shape[:2]

tx, ty = 50, 30
angle = 45
M_rotate = cv2.getRotationMatrix2D((w/2, h/2), angle, 1)
M_translate = np.float32([[1, 0, tx], [0, 1, ty]])
M = M_rotate + np.array([[0, 0, tx], [0, 0, ty]])
affine_img = cv2.warpAffine(img, M, (w, h))

map_x = np.zeros((h, w), dtype=np.float32)
map_y = np.zeros((h, w), dtype=np.float32)
for i in range(h):
    for j in range(w):
        map_x[i, j] = (j / w) ** 7 * w
        map_y[i, j] = i
nonlinear_img = cv2.remap(affine_img, map_x, map_y, cv2.INTER_LINEAR)

cv2.imwrite('output_affine_lab6.jpg', affine_img)
cv2.imwrite('output_nonlinear_lab6.jpg', nonlinear_img)

with open('output_affine_lab6.ppm', 'w') as f:
    f.write(f'P3\n{w} {h}\n255\n')
    for i in range(h):
        for j in range(w):
            b, g, r = affine_img[i, j]
            f.write(f'{r} {g} {b} ')

with open('output_nonlinear_lab6.ppm', 'w') as f:
    f.write(f'P3\n{w} {h}\n255\n')
    for i in range(h):
        for j in range(w):
            b, g, r = nonlinear_img[i, j]
            f.write(f'{r} {g} {b} ')
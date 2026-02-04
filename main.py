# # import cv2
# # image_color = cv2.imread('image.jpg')
# # image_sub = cv2.subtract(image_color, 100)
# # cv2.imshow('subtracted', image_sub)
# # cv2.waitKey(-1)
#
# import cv2
# import matplotlib.pyplot as plt
#
# # Read a grayscale image
# image = cv2.imread('image.jpg')
# image_RGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
# # Subtract an intensity value from all pixels
# subtracted_image = cv2.subtract(image_RGB, 100)
# # Display original and subtracted images
# plt.subplot(1, 2, 1)
# plt.imshow(image_RGB)
# plt.title('Original Image')
# plt.axis('off')
# plt.subplot(1, 2, 2)
# plt.imshow(subtracted_image)
# plt.title('Subtracted Image (-100)')
# plt.axis('off')
# plt.show()

# import cv2
# image_color = cv2.imread('image.jpg')
# image_add = cv2.add(image_color, 100)
# cv2.imshow('added', image_add)
# cv2.waitKey(-1)
# import cv2
# import matplotlib.pyplot as plt
#
# image = cv2.imread('image.jpg')
# image_RGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
#
# added_image = cv2.add(image_RGB, 100)
#
# plt.subplot(1, 2, 1)
# plt.imshow(image_RGB)
# plt.title('Original Image')
# plt.axis('off')
# plt.subplot(1, 2, 2)
# plt.imshow(added_image)
# plt.title('Added Image (100)')
# plt.axis('off')
# plt.show()

#
# import cv2
# import matplotlib.pyplot as plt
#
# img = cv2.imread("image.jpg")
#
# img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
#
# red_boost = img_rgb.copy()
#
#
# red_boost[:, :, 0] = cv2.add(red_boost[:, :, 0], 100)
#
# plt.subplot(1,2,1)
# plt.imshow(img_rgb)
# plt.title("Original")
# plt.axis("off")
#
# plt.subplot(1,2,2)
# plt.imshow(red_boost)
# plt.title("Red Channel +100")
# plt.axis("off")
#
# plt.show()
#
# import cv2
# import matplotlib.pyplot as plt
# image = cv2.imread('image.jpg')
# image_RGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
# multiplied_image = cv2.multiply(image_RGB, 2)
# plt.subplot(1, 2, 1)
# plt.imshow(image_RGB)
# plt.title('Original Image')
# plt.axis('off')
# plt.subplot(1, 2, 2)
# plt.imshow(multiplied_image)
# plt.title('Multiplied Image 2')
# plt.axis('off')
# plt.show()
#
#
# import cv2
# import matplotlib.pyplot as plt
#
# image = cv2.imread('image.jpg')
# image_RGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
#
# multiplied_image = cv2.divide(image_RGB, 2)
#
# plt.subplot(1, 2, 1)
# plt.imshow(image_RGB)
# plt.title('Original Image')
# plt.axis('off')
# plt.subplot(1, 2, 2)
# plt.imshow(multiplied_image)
# plt.title('Divided Image 2')
# plt.axis('off')
# plt.show()

import cv2
import matplotlib.pyplot as plt

img = cv2.imread("image.jpg")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

div3 = cv2.divide(img_rgb, 3.0)
div05 = cv2.divide(img_rgb, 0.5)

plt.subplot(1,3,1)
plt.imshow(img_rgb)
plt.title("original")
plt.axis("off")

plt.subplot(1,3,2)
plt.imshow(div3)
plt.title("divided by 3")
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(div05)
plt.title("divided by 0.5")
plt.axis("off")

plt.show()

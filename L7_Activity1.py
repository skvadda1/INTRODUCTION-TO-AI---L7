import cv2

image = cv2.imread('mysterious.jpg')
if image is None:
    raise FileNotFoundError("File not found. 404.")
cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Loaded Image', 800,500)

cv2.imshow('Loaded Image', image)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(f"Image Dimensions: {image.shape}")



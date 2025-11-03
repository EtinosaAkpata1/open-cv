import cv2
# Load the image 
image = cv2.imread('example.jpg')
# Resize the window to a specific size without resizing the image 
cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL) # Create a resizable window
cv2.resizeWindow('Loaded Image', 800, 500) 
cv2.imshow('Loaded Image', image)
cv2.waitKey(0)
cv2.destroyAllWindows() 
print(f"Image Dimensions:{image.shape}")
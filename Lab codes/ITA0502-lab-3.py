import cv2
import os

# Input image path
image_path = r"C:\Users\armur\OneDrive\Documents\ITA0502 Computer vision\lab3.jpg"

# Read input image
img = cv2.imread(image_path)

if img is None:
    print("Error: Image not found!")
else:
    print("Image loaded successfully!")

    # Resize dimensions
    width = 500
    height = 500

    # Nearest Neighbour Interpolation
    nearest = cv2.resize(img, (width, height),
                         interpolation=cv2.INTER_NEAREST)

    # Bilinear Interpolation
    bilinear = cv2.resize(img, (width, height),
                          interpolation=cv2.INTER_LINEAR)

    # Bicubic Interpolation
    bicubic = cv2.resize(img, (width, height),
                         interpolation=cv2.INTER_CUBIC)

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("Nearest Neighbour", nearest)
    cv2.imshow("Bilinear", bilinear)
    cv2.imshow("Bicubic", bicubic)

    # Save output images in the same folder
    folder = os.path.dirname(image_path)

    cv2.imwrite(os.path.join(folder, "nearest.jpg"), nearest)
    cv2.imwrite(os.path.join(folder, "bilinear.jpg"), bilinear)
    cv2.imwrite(os.path.join(folder, "bicubic.jpg"), bicubic)

    print("All resized images saved successfully!")

    # Wait and close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()

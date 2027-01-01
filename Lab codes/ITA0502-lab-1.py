
import cv2
import os

# Input image path
image_path = r"C:\Users\armur\OneDrive\Documents\ITA0502 Computer vision\lab.jpg"

# Read the image
img = cv2.imread(image_path)

# Check image availability
if img is None:
    print("Error: Image not found. Check the file path!")
else:
    print("Image loaded successfully!")

    # Rotate by 90 degrees
    rotate_90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    # Rotate by 180 degrees
    rotate_180 = cv2.rotate(img, cv2.ROTATE_180)

    # Rotate by 270 degrees
    rotate_270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("90 Degree Rotation", rotate_90)
    cv2.imshow("180 Degree Rotation", rotate_180)
    cv2.imshow("270 Degree Rotation", rotate_270)

    # Save output images in the same folder
    output_folder = os.path.dirname(image_path)

    cv2.imwrite(os.path.join(output_folder, "lab_90.jpg"), rotate_90)
    cv2.imwrite(os.path.join(output_folder, "lab_180.jpg"), rotate_180)
    cv2.imwrite(os.path.join(output_folder, "lab_270.jpg"), rotate_270)

    print("All rotated images saved successfully!")

    # Close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()

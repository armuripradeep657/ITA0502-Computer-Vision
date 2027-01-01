import cv2
# Read input image
image_path = r"C:\Users\armur\OneDrive\Documents\ITA0502 Computer vision\lab2.png"
img = cv2.imread(image_path)

if img is None:
    print("Error: Image not found!")
else:
    print("Image loaded successfully!")

    # Select rectangular ROI
    roi = cv2.selectROI("Select ROI", img)

    x, y, w, h = roi

    if w > 0 and h > 0:

        # Copy selected ROI
        copied_roi = img[y:y+h, x:x+w].copy()

        # Destination position
        new_x = 100
        new_y = 100

        # Check image boundaries
        if new_x + w <= img.shape[1] and new_y + h <= img.shape[0]:

            # Paste ROI
            img[new_y:new_y+h, new_x:new_x+w] = copied_roi

            # Display images
            cv2.imshow("Copied ROI", copied_roi)
            cv2.imshow("Final Image", img)

            # Save output image
            output_path = r"C:\Users\armur\OneDrive\Documents\ITA0502 Computer vision\lab2_output.png"
            cv2.imwrite(output_path, img)

            print("ROI copied and pasted successfully!")
            print("Image saved as lab2_output.png")

        else:
            print("Destination is outside image boundaries!")

    else:
        print("No ROI selected!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()

import cv2
img=cv2.imread(r"C:\Users\armur\OneDrive\Documents\ITA0502 Computer vision\lab10.png")
if img is None:
    print("Image not loaded")
else:
    roi=cv2.selectROI("Select ROI",img,False)
    x,y,w,h=roi
    if w>0 and h>0:
        cropped=img[y:y+h,x:x+w]
        cv2.imwrite("10_roi.png",cropped)
        cv2.imshow("Original Image",img)
        cv2.imshow("Extracted ROI",cropped)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

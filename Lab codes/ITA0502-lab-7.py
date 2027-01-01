import cv2
img=cv2.imread(r"C:\Users\armur\OneDrive\Documents\ITA0502 Computer vision\lab7.png")
h,w=img.shape[:2]
half=cv2.resize(img,(w//2,h//2))
twice=cv2.resize(img,(w*2,h*2))
cv2.imwrite("7_half.png",half)
cv2.imwrite("7_twice.png",twice)
cv2.imshow("7_Original Image",img)
cv2.imshow("7_Half Size",half)
cv2.imshow("7_Twice Size",twice)
cv2.waitKey(0)
cv2.destroyAllWindows()

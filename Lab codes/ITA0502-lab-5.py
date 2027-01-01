import cv2
img=cv2.imread(r"C:\Users\armur\OneDrive\Documents\ITA0502 Computer vision\lab5.png")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
cv2.imwrite("lab5_grayscale.png",gray)
cv2.imshow("Color Image",img)
cv2.imshow("Grayscale Image",gray)
cv2.waitKey(0)
cv2.destroyAllWindows()

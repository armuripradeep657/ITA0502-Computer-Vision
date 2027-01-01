import cv2
img=cv2.imread(r"C:\Users\armur\OneDrive\Documents\ITA0502 Computer vision\lab9.png")
if img is None:
    print("Image not loaded")
else:
    h,w,c=img.shape
    print("Image loaded successfully")
    print("Width:",w)
    print("Height:",h)
    print("Number of Channels:",c)
    cv2.imshow("Experiment 9",img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

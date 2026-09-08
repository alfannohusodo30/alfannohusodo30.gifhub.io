import cv2 as cv

images = cv.imread("jokowi.png")
print(images.shape)




tinggi, lebar, _ = images.shape
print (f"info : Lebar{lebar} px, Tinggi: {tinggi} px ")

y_start = 10
y_end = 1500

x_start = 50
x_end = 1000

crop = images[x_start: x_end, y_start: y_end]

blackwhitefilter = cv.cvtColor(crop,cv.COLOR_BGR2GRAY)

text = "Bentuk Asli Melvin"
font = cv.FONT_HERSHEY_COMPLEX
fontsize = 1
textcolor = (255,255,255)
thickness = thickness= 2 #bisa taroh disini thicknessnya ataupun
cv.putText(blackwhitefilter, text,(100, tinggi-59), font,fontsize,textcolor,thickness, cv.LINE_AA) #disini juga bisa

newfilename = "result.jpg"
cv.imwrite(newfilename, blackwhitefilter)
print(f"Image Saved as {newfilename}")

cv.imshow("foto",blackwhitefilter)
cv.imshow("gambar",images)
cv.waitKey(0)
cv.destroyAllWindows()
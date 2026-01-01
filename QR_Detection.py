import cv2 as cv
import webbrowser

cap=cv.VideoCapture(0)
detector=cv.QRCodeDetector()
while True:
    _,frame=cap.read()
    data,bbox,_=detector.detectAndDecode(frame)

    if data:
        print("QR Code Detected -> ",data)
        if (data.startswith("https://") or data.startswith("http://")):
            webbrowser.open(data)
            break
    cv.imshow("QR Code",frame)
    if cv.waitKey(20) & 0xFF==ord('q'):
        break
cap.release()
cv.destroyAllWindows()
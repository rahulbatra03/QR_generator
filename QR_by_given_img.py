import qrcode
from PIL import Image

#change the functionality or error of given Qr
qr = qrcode.QRCode(version=1,error_correction=qrcode.constants.ERROR_CORRECT_H,
                   box_size=10,border=4,)
qr.add_data("https://github.com/rahulbatra03")
qr.make(fit=True)
img=qr.make_image(fill_color="blue",back_color="red")
img.save("GITHUB_2.png") 


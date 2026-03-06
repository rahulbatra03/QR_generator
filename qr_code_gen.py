import qrcode as qr
img = qr.make("https://github.com/rahulbatra03") #Replace any url,number or text to generate the QR code
img.save("Git.png") #saved file name

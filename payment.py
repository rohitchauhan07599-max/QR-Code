
import qrcode

#taking UPI ID as a input
upi_id = input("enter your UPI ID :-")

#upi:\\pay?pa=UPI_ID&apn=NAME&am=Amoubt&cu=CURRENCY&tn=MESSAGE

# defining the payment URL based on the UPI ID and the payment app
# you can modify these URLs based on the payment apps you want to support

phonepe_url = f'upi://pay?pa={upi_id}&pn=recipent%20Name&mc=1234'
paytm_url = f'upi://pay?pa={upi_id}&pn=recipent%20Name&mc=1234'
googlr_pay_url = f'upi://pay?pa={upi_id}&pn=recipent%20Name&mc=1234'

# Create QR codes for each payment app
phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(googlr_pay_url)
                            
# save the QR code to image file (optional)
phonepe_qr.save('phonepe_qr.png')
paytm_qr.save('paytm_qr.png')
google_pay_qr.save('google_pay_qr.png')

# display the QR codes (you may need to install PIL/pillow library)
phonepe_qr.show()
paytm_qr.show()
google_pay_qr.show()
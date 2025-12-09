import qrcode


upi_id = input("Enter your UPI ID: ")
recipient_name = input("Enter the recipient's name: ")


print("Select the payment app:")
print("1. Paytm")
print("2. PhonePe")
print("3. Google Pay")
choice = input("Enter your choice (1/2/3): ")


if choice == "1":
    upi_url = f'upi://pay?pa={upi_id}&pn={recipient_name}'
    filename = "paytm_qr.png"
elif choice == "2":
    upi_url = f'upi://pay?pa={upi_id}&pn={recipient_name}'
    filename = "phonepe_qr.png"
elif choice == "3":
    upi_url = f'upi://pay?pa={upi_id}&pn={recipient_name}'
    filename = "google_pay_qr.png"
else:
    print("Invalid choice. Please select 1, 2, or 3.")
    exit()


qr = qrcode.make(upi_url)
qr.save(filename)
qr.show()



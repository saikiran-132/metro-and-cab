import streamlit as st
import qrcode
from io import BytesIO
import uuid

# ---------- QR generation ----------
def generate_qr(data):
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(data)
    qr.make(fit=True)
    return qr.make_image(fill_color="black", back_color="white")

# ---------- Page config ----------
st.set_page_config(page_title="Metro Ticket Booking")

st.title("🚇 Metro Ticket Booking System with Cab & QR")

# ---------- Stations ----------
stations = ["Ameerpet", "Miyapur", "LB Nagar", "KPHB", "JNTU"]

# ---------- Inputs ----------
name = st.text_input("Passenger Name")
source = st.selectbox("Source Station", stations)
destination = st.selectbox("Destination Station", stations)
no_tickets = st.number_input("Number of Tickets", min_value=1, value=1)


cab_required = st.radio("Do You Need a Cab?", ["Yes", "No"])

cab_source = "Not Required"
cab_destination = "Not Required"

if cab_required == "Yes":
    cab_source = st.selectbox("Cab Pickup Point", stations)
    cab_destination = st.selectbox("Cab Drop Point", stations)


price_per_ticket = 30
cab_charge = 50 if cab_required == "Yes" else 0

total_amount = (no_tickets * price_per_ticket) + cab_charge

st.info(f" Ticket Amount: {no_tickets * price_per_ticket}")
st.info(f"Cab Charges: {cab_charge}")
st.success(f" Total Amount: {total_amount}")


if st.button("Book Ticket and Generate QR"):

    if name.strip() == "":
        st.error(" Please enter passenger name")

    elif source == destination:
        st.error(" Source and destination cannot be the same")

    elif cab_required == "Yes" and cab_source == cab_destination:
        st.error(" Cab pickup and drop cannot be the same")

    else:
        booking_id = str(uuid.uuid4())[:8]

        qr_data = (
            f"Booking ID: {booking_id}\n"
            f"Name: {name}\n"
            f"From: {source}\n"
            f"To: {destination}\n"
            f"Tickets: {no_tickets}\n"
            f"Cab Required: {cab_required}\n"
            f"Cab Pickup: {cab_source}\n"
            f"Cab Drop: {cab_destination}\n"
            f"Total Amount: {total_amount}"
        )

        qr_img = generate_qr(qr_data)

        st.success(" Ticket booked successfully!")

        st.write(" Ticket Details")
        st.write(f"Booking ID: {booking_id}")
        st.write(f"Passenger: {name}")
        st.write(f"From: {source}")
        st.write(f"To: {destination}")
        st.write(f"Tickets: {no_tickets}")
        st.write(f"Cab Required:{cab_required}")
        st.write(f"Total Paid:{total_amount}")

        buf = BytesIO()
        qr_img.save(buf, format="PNG")
        st.image(buf.getvalue(), width=250)

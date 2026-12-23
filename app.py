
import os
import uuid
from io import BytesIO
from datetime import datetime

import qrcode
from dotenv import load_dotenv
from flask import Flask, render_template, request
from flask_mail import Mail, Message
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

load_dotenv()

app = Flask(__name__)

# Gmail configuration
app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USERNAME"] = os.getenv("MAIL_USERNAME")
app.config["MAIL_PASSWORD"] = os.getenv("MAIL_PASSWORD")
app.config["MAIL_DEFAULT_SENDER"] = os.getenv("MAIL_USERNAME")

mail = Mail(app)

movies = [
    "RRR",
    "Baahubali 2",
    "Salaar",
    "Kalki 2898 AD",
    "Sita Ramam",
    "Arjun Reddy",
    "Pushpa 2: The Rule",
    "Devara: Part 1",
    "Hanu-Man"
]

# Temporary storage for local testing
booked_seats = {}
bookings = {}

SEAT_PRICE = 150


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login")
def login():
    return render_template("login.html")


@app.route("/register")
def register():
    return render_template("register.html")


@app.route("/book/<movie>")
def book(movie):
    if movie not in movies:
        return "Movie not found", 404

    rows = ["A", "B", "C", "D", "E"]
    seats = []

    movie_booked = booked_seats.get(movie, [])

    for row in rows:
        for number in range(1, 9):
            seat = f"{row}{number}"
            seats.append({
                "name": seat,
                "booked": seat in movie_booked
            })

    return render_template(
        "seats.html",
        movie=movie,
        seats=seats,
        seat_price=SEAT_PRICE
    )


def generate_ticket_pdf(booking):
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)

    width, height = A4

    pdf.setTitle("Movie Magic E-Ticket")

    pdf.setFont("Helvetica-Bold", 25)
    pdf.drawCentredString(width / 2, height - 70, "MOVIE MAGIC")

    pdf.setFont("Helvetica-Bold", 19)
    pdf.drawCentredString(width / 2, height - 120, "MOVIE TICKET")

    pdf.line(50, height - 140, width - 50, height - 140)

    details = [
        ("Booking ID", booking["booking_id"]),
        ("Customer Name", booking["name"]),
        ("Movie", booking["movie"]),
        ("Email", booking["email"]),
        ("Mobile", booking["mobile"]),
        ("Seats", ", ".join(booking["seats"])),
        ("Number of Tickets", str(len(booking["seats"]))),
        ("Ticket Price", f"Rs. {SEAT_PRICE}"),
        ("Total Amount", f"Rs. {booking['total']}"),
        ("Booking Date", booking["booking_date"]),
        ("Payment Status", "Free Demo Booking - No Payment")
    ]

    y = height - 190

    for label, value in details:
        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(65, y, label + ":")

        pdf.setFont("Helvetica", 11)
        pdf.drawString(220, y, value[:65])

        y -= 28

    # Generate QR code
    qr_data = (
        f"Movie Magic Booking\n"
        f"Booking ID: {booking['booking_id']}\n"
        f"Movie: {booking['movie']}\n"
        f"Seats: {', '.join(booking['seats'])}"
    )

    qr = qrcode.make(qr_data)

    qr_buffer = BytesIO()
    qr.save(qr_buffer, format="PNG")
    qr_buffer.seek(0)

    from reportlab.lib.utils import ImageReader

    pdf.drawImage(
        ImageReader(qr_buffer),
        width / 2 - 65,
        150,
        width=130,
        height=130
    )

    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(
        width / 2,
        125,
        "Show this ticket at the cinema entrance."
    )

    pdf.drawCentredString(
        width / 2,
        105,
        "Thank you for booking with Movie Magic!"
    )

    pdf.save()

    buffer.seek(0)
    return buffer


def send_ticket_email(booking, pdf_buffer):
    if not app.config["MAIL_USERNAME"] or not app.config["MAIL_PASSWORD"]:
        raise ValueError("Gmail settings are missing from the .env file.")

    message = Message(
        subject=f"Your Movie Magic Ticket - {booking['booking_id']}",
        recipients=[booking["email"]]
    )

    message.body = f"""
Hello {booking['name']},

Your movie ticket has been booked successfully!

Movie: {booking['movie']}
Seats: {', '.join(booking['seats'])}
Booking ID: {booking['booking_id']}
Total: Rs. {booking['total']}

Your PDF ticket is attached to this email.

Thank you for choosing Movie Magic!
"""

    message.attach(
        filename=f"MovieMagic_{booking['booking_id']}.pdf",
        content_type="application/pdf",
        data=pdf_buffer.getvalue()
    )

    mail.send(message)


@app.route("/confirm/<movie>", methods=["POST"])
def confirm(movie):
    if movie not in movies:
        return "Movie not found", 404

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    mobile = request.form.get("mobile", "").strip()

    selected_seats = request.form.getlist("seats")

    if not name or not email or not mobile:
        return "Please enter all customer details.", 400

    if len(name) > 100 or len(email) > 254:
        return "Customer details are too long.", 400

    if "@" not in email or "." not in email:
        return "Please enter a valid email address.", 400

    if not mobile.isdigit() or len(mobile) != 10:
        return "Please enter a valid 10-digit mobile number.", 400

    if not selected_seats:
        return "Please select at least one seat.", 400

    valid_seats = {
        f"{row}{number}"
        for row in ["A", "B", "C", "D", "E"]
        for number in range(1, 9)
    }

    if (
        len(selected_seats) != len(set(selected_seats))
        or any(seat not in valid_seats for seat in selected_seats)
    ):
        return "Invalid seat selection.", 400

    movie_booked = booked_seats.get(movie, [])

    if any(seat in movie_booked for seat in selected_seats):
        return "One or more seats are already booked. Please select again.", 409

    booking_id = "MM" + uuid.uuid4().hex[:10].upper()
    total = len(selected_seats) * SEAT_PRICE

    booking = {
        "booking_id": booking_id,
        "name": name,
        "email": email,
        "mobile": mobile,
        "movie": movie,
        "seats": selected_seats,
        "total": total,
        "booking_date": datetime.now().strftime("%d-%m-%Y %I:%M %p"),
        "status": "Confirmed"
    }

    pdf_buffer = generate_ticket_pdf(booking)

    # Send email before reserving the seats
    try:
        send_ticket_email(booking, pdf_buffer)
    except Exception:
        app.logger.exception("Ticket email delivery failed")
        return (
            "Booking email could not be sent. Please check your Gmail "
            "configuration and try again. No seats have been reserved.",
            500
        )

    booked_seats.setdefault(movie, []).extend(selected_seats)
    bookings[booking_id] = booking

    return render_template(
        "confirmation.html",
        movie=movie,
        selected_seats=selected_seats,
        total=total,
        booking=booking,
        email_sent=True
    )


if __name__ == "__main__":
    app.run(debug=True)

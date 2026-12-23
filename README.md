
# 🎬 Movie Magic – Smart Movie Ticket Booking System

Movie Magic is a web-based movie ticket booking application developed using Python Flask. Users can browse movies, select seats, enter customer details, and receive movie tickets through email.

## 🚀 Features

- Browse available movies
- Movie search functionality
- User login and registration pages
- Movie seat selection
- Real-time seat selection summary
- Customer details collection
- Automatic booking ID generation
- PDF movie ticket generation
- QR code generation for tickets
- Email ticket delivery using Gmail SMTP
- Booking confirmation page
- Demo booking without real payment

## 🛠️ Technologies Used

**Frontend**
- HTML
- CSS
- JavaScript
- Bootstrap (if used)

**Backend**
- Python
- Flask

**Libraries**
- Flask-Mail
- Boto3
- Python-dotenv
- QRCode
- ReportLab

**Cloud Technologies**
- AWS EC2
- AWS DynamoDB
- AWS IAM

## 📁 Project Structure

```text
MovieMagic/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── seats.html
│   └── confirmation.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   └── images/
│
└── venv/
```

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/MunagapatiNarendra/Movie---Magic.git
```

### 2. Open Project

```bash
cd Movie---Magic
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root:

```env
MAIL_USERNAME=yourgmail@gmail.com
MAIL_PASSWORD=your_gmail_app_password
```

Never upload your `.env` file to GitHub.

### 7. Run Application

```bash
python app.py
```

Open your browser:

http://127.0.0.1:5000

## 🎟️ Booking Process

1. Select a movie.
2. Select available seats.
3. Enter customer details.
4. Confirm your booking.
5. Generate a PDF ticket with QR code.
6. Receive the ticket through email.

## 💳 Payment Information

This version uses demo booking without real online payments. The displayed ticket amount is for demonstration purposes only.

## 📧 Ticket Delivery

Movie Magic uses Gmail SMTP to send PDF movie tickets to customers.

WhatsApp automatic delivery is planned for a future integration.

## ☁️ AWS Deployment

The project is designed for cloud deployment using:

- AWS EC2 for application hosting
- AWS DynamoDB for database storage
- AWS IAM for secure AWS permissions

## ⚠️ Current Project Limitations

- Booking records and booked seats currently use temporary in-memory storage.
- Data is lost when the Flask application restarts.
- Permanent DynamoDB booking integration is a future improvement.
- WhatsApp ticket delivery is not yet implemented.

## 👥 Project

**Project Name:** Movie Magic  
**Project Type:** Certificate Program Group Project  
**Project Domain:** Cloud Computing and Web Development

## 👨‍💻 Developer

Munagapati Narendra

## 📌 GitHub Repository

https://github.com/MunagapatiNarendra/Movie---Magic

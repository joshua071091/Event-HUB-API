# 🎟️ EventHub API

A Django REST Framework based backend system for managing events and seat reservations.

---

## 🚀 Overview

EventHub is a ticketing backend system where users can:

* Browse events
* Reserve seats
* Cancel reservations

The system ensures **seat availability validation** and prevents **overbooking scenarios**.

---

## 🛠️ Tech Stack

* Python
* Django
* Django REST Framework
* MySQL

---

## 📁 Project Structure

```
eventhub/
├── manage.py
├── eventhub/
│   ├── settings.py
│   └── urls.py
├── events/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── middleware.py
│   └── migrations/
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run the Project

### 1. Clone the Repository

```
git clone https://github.com/joshua071091/Event-HUB-API.git
cd eventhub
```

### 2. Create Virtual Environment

```
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Configure Database (MySQL)

```
CREATE DATABASE eventhub_db;
```

Update `settings.py` accordingly.

### 5. Run Migrations

```
python manage.py makemigrations
python manage.py migrate
```

### 6. Run Server

```
python manage.py runserver
```

API will be available at:

```
http://127.0.0.1:8000/api/
```

---

## 🌐 What Each Endpoint Does

### 🎉 Events

| Method | Endpoint                       | Description             |
| ------ | ------------------------------ | ----------------------- |
| GET    | `/api/events/`                 | Fetch all events        |
| POST   | `/api/events/`                 | Create a new event      |
| GET    | `/api/events/?status=upcoming` | Filter events by status |
| GET    | `/api/events/?venue=bangalore` | Filter events by venue  |

---

### 🎫 Reservations

| Method | Endpoint                         | Description                           |
| ------ | -------------------------------- | ------------------------------------- |
| GET    | `/api/reservations/`             | Fetch all reservations                |
| POST   | `/api/reservations/`             | Create a reservation and deduct seats |
| POST   | `/api/reservations/{id}/cancel/` | Cancel reservation and restore seats  |
| GET    | `/api/reservations/?event_id=1`  | Get reservations for a specific event |

---

## 📥 Sample Requests

### Create Event

```json
{
  "title": "PyCon India 2025",
  "venue": "Bangalore",
  "date": "2025-09-20",
  "total_seats": 500,
  "available_seats": 500,
  "status": "upcoming"
}
```

---

### Reserve Seats

```json
{
  "event": 1,
  "attendee_name": "Priya Sharma",
  "attendee_email": "priya@example.com",
  "seats_reserved": 2
}
```

---

## 🧠 One Design Decision and Why

### Seat Deduction in Serializer (`create()` method)

**Decision:**
Seat deduction logic is handled inside the serializer’s `create()` method.

**Why:**

* Ensures reservation creation and seat update happen together
* Keeps business logic centralized
* Prevents inconsistencies between reservation and seat count

**Note:**
In production, this should use:

```python
from django.db import transaction

with transaction.atomic():
    # safe booking logic
```

This avoids race conditions when multiple users book simultaneously.

---

## 🔐 Middleware

Custom middleware logs:

* Request method
* Endpoint
* Status code
* Response time

---

## 📸 API Testing Screenshots

Successfull Reservation:
![alt text](<Successfull Reservation.png>)

Over Booking Failure:
![alt text](<Over Booking.png>)

Successfull Reservation cancellation:
![alt text](<Reservation Cancelled.png>)

## 👨‍💻 Author

Joshua Rajkumar

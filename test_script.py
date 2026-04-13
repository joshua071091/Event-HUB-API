import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eventhub.settings')
django.setup()

from django.test import Client
c = Client()
response = c.get('/api/events/')
print(response.status_code)
print(response.content)

response = c.post('/api/events/', {
    'title': 'Test Event',
    'venue': 'Test Venue',
    'date': '2026-05-01',
    'total_seats': 100,
    'available_seats': 100,
    'status': 'upcoming'
})
print("POST response:", response.status_code, response.content)
response = c.post('/api/reservations/', {
    'event': 1,
    'attendee_name': 'Test User',
    'attendee_email': 'test@example.com',
    'seats_reserved': 2
})
print("Reservation POST:", response.status_code, response.content)

response = c.post('/api/reservations/1/cancel/')
print("Reservation Cancel POST:", response.status_code, response.content)

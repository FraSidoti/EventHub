# backend/app/routes/admin.py
- GET /api/admin/users (lista utenti)
- PUT /api/admin/users/<id>/ban (ban utente)
- PUT /api/admin/users/<id>/role (cambia ruolo)
- GET /api/admin/reviews/flagged (recensioni segnalate)
- PUT /api/admin/reviews/<id>/moderate (modera recensione)
- GET /api/admin/statistics (dashboard stats - organizer)
- GET /api/admin/events/<id>/attendees/csv (export CSV)
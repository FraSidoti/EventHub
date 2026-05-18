# backend/app/models/event.py
from app import db
from datetime import datetime

class Event(db.Model):
    __tablename__ = 'events'
    
    id = db.Column(db.Integer, primary_key=True)
    organizer_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    date = db.Column(db.DateTime, nullable=False, index=True)
    end_date = db.Column(db.DateTime)
    location = db.Column(db.String(200))
    city = db.Column(db.String(100), index=True)
    category = db.Column(db.String(50), index=True)
    price = db.Column(db.Float, default=0.0)
    max_participants = db.Column(db.Integer)
    image_path = db.Column(db.String(500))
    status = db.Column(db.String(20), default='published')  # draft, published, cancelled
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relazioni
    bookings = db.relationship('Booking', backref='event', lazy='dynamic')
    reviews = db.relationship('Review', backref='event', lazy='dynamic')
    
    @property
    def available_spots(self):
        if not self.max_participants:
            return None
        confirmed_bookings = self.bookings.filter_by(is_confirmed=True, is_cancelled=False).count()
        return self.max_participants - confirmed_bookings
    
    def to_dict(self):
        return {
            'id': self.id,
            'organizer_id': self.organizer_id,
            'title': self.title,
            'description': self.description,
            'date': self.date.isoformat(),
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'location': self.location,
            'city': self.city,
            'category': self.category,
            'price': self.price,
            'max_participants': self.max_participants,
            'available_spots': self.available_spots,
            'image_url': f"/api/uploads/{self.image_path}" if self.image_path else None,
            'status': self.status
        }
    
    def __repr__(self):
        return f'<Event {self.title}>'
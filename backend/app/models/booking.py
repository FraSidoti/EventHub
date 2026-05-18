# backend/app/models/booking.py
from app import db
from datetime import datetime
import uuid

class Booking(db.Model):
    __tablename__ = 'bookings'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    event_id = db.Column(db.Integer, db.ForeignKey('events.id'), nullable=False)
    qr_code = db.Column(db.String(500), unique=True, default=lambda: str(uuid.uuid4()))
    booking_date = db.Column(db.DateTime, default=datetime.utcnow)
    is_confirmed = db.Column(db.Boolean, default=False)
    is_cancelled = db.Column(db.Boolean, default=False)
    
    __table_args__ = (db.UniqueConstraint('user_id', 'event_id', name='unique_booking'),)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'event_id': self.event_id,
            'qr_code': self.qr_code,
            'booking_date': self.booking_date.isoformat(),
            'is_confirmed': self.is_confirmed,
            'is_cancelled': self.is_cancelled,
            'event': self.event.to_dict() if self.event else None
        }
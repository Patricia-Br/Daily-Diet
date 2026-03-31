from database import db
from datetime import datetime, timezone

class Meal(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  name = db.Column(db.String(30), nullable=False, unique=False)
  description = db.Column(db.String, nullable=False)
  date_time = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))
  is_diet = db.Column(db.String, nullable=False)
from app import db

class Property(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    address = db.Column(db.String(500), index=True, unique=True)
    start_date = db.Column(db.DateTime)
    duration = db.Column(db.Integer)
    rent = db.Column(db.Float)
    
class Assessment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    Title = db.Column(db.String(500), index = True)
    moduleCode = db.Column(db.String)
    deadline = db.Column(db.DateTime)
    description = db.Column(db.String(500))
    completed = db.Column(db.Boolean)
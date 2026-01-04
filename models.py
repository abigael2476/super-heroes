from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from sqlalchemy.orm import validates

# Naming convention for the database constraints to avoid errors during migrations
# "ix": Index, "uq": Unique Constraint, "ck": Check Constraint, "fk": Foreign Key, "pk": Primary Key
naming_convention = {
    "ix": 'ix_%(column_0_label)s',
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s"
}

# Initialize MetaData with the naming convention
metadata = MetaData(naming_convention=naming_convention)
db = SQLAlchemy(metadata=metadata)

class Hero(db.Model):
    __tablename__ = 'heroes'

    # Columns for the heroes table
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    super_name = db.Column(db.String)
    # Server default means the database sets the time on creation
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    # onupdate means the database updates this time whenever the row is modified
    updated_at = db.Column(db.DateTime, onupdate=db.func.now())

    # Relationship to HeroPower model
    # back_populates: allows us to access the hero from a HeroPower instance (hero_power.hero)
    # cascade='all, delete-orphan': If a Hero is deleted, all their associated HeroPowers are also deleted automatically
    hero_powers = db.relationship('HeroPower', back_populates='hero', cascade='all, delete-orphan')

    # Custom serialization method to convert object to dictionary
    # include_powers: flag to determine if we should nest the power data (used in GET /heroes/:id)
    def to_dict(self, include_powers=False):
        data = {
            "id": self.id,
            "name": self.name,
            "super_name": self.super_name
        }
        if include_powers:
            data["hero_powers"] = [hp.to_dict() for hp in self.hero_powers]
        return data

    def __repr__(self):
        return f'<Hero {self.name} {self.super_name}>'

class Power(db.Model):
    __tablename__ = 'powers'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    description = db.Column(db.String)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, onupdate=db.func.now())

    # Relationships
    hero_powers = db.relationship('HeroPower', back_populates='power', cascade='all, delete-orphan')

    # Validations using SQLAlchemy's @validates decorator
    # This runs whenever we try to set values for the columns
    @validates('description')
    def validate_description(self, key, description):
        if not description:
            raise ValueError("Description must be present")
        # Ensure description is at least 20 characters long as per requirements
        if len(description) < 20:
            raise ValueError("Description must be at least 20 characters long")
        return description

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description
        }

    def __repr__(self):
        return f'<Power {self.name}>'

class HeroPower(db.Model):
    __tablename__ = 'hero_powers'

    id = db.Column(db.Integer, primary_key=True)
    strength = db.Column(db.String)
    hero_id = db.Column(db.Integer, db.ForeignKey('heroes.id'))
    power_id = db.Column(db.Integer, db.ForeignKey('powers.id'))
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    updated_at = db.Column(db.DateTime, onupdate=db.func.now())

    # Relationships
    hero = db.relationship('Hero', back_populates='hero_powers')
    power = db.relationship('Power', back_populates='hero_powers')

    # Validates that strength is one of the allowed values
    @validates('strength')
    def validate_strength(self, key, strength):
        valid_strengths = ['Strong', 'Weak', 'Average']
        if strength not in valid_strengths:
            raise ValueError(f"Strength must be one of: {', '.join(valid_strengths)}")
        return strength

    def to_dict(self):
        return {
            "id": self.id,
            "hero_id": self.hero_id,
            "power_id": self.power_id,
            "strength": self.strength,
            "hero": self.hero.to_dict(),
            "power": self.power.to_dict()
        }

    def __repr__(self):
        return f'<HeroPower {self.strength}>'

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Integer, ForeignKey, Enum, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List, Optional
import enum

db = SQLAlchemy()

class FavoriteType(enum.Enum):
    CHARACTER = "character"
    PLANET = "planet"

class User(db.Model):
    __tablename__= "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
   
    favorites: Mapped[List["Favorite"]] = relationship(back_populates="user", cascade="all, delete-orphan")


    def serialize(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "favorites": [fav.serialize_basic() for fav in self.favorites]

          
        }

class Character(db.Model):
    __tablename__="characters"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100),nullable=False)
    gender: Mapped[Optional[str]] = mapped_column(String(20))
    hair_color: Mapped[Optional[str]] = mapped_column(String(30))
    eye_color: Mapped[Optional[str]] = mapped_column(String(30))

    favorites: Mapped[List["Favorite"]] = relationship(back_populates="character")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "gender": self.gender,
            "hair_color": self.hair_color,
            "eye_color": self.eye_color
        }
    

class Planet(db.Model):
    __tablename__ = "planets"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    terrain: Mapped[Optional[str]] = mapped_column(String(100))
    population: Mapped[Optional[str]] = mapped_column()

    favorites: Mapped[List["Favorite"]] = relationship(back_populates="planet")

    def serialize(self):
        return {
            "id":self.id,
            "name":self.name,
            "terrain":self.terrain,
            "population":self.population
        }
    

class Favorite(db.Model):
    __tablename__ = "favorites"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"),nullable=False)
    favorite_type: Mapped[FavoriteType] = mapped_column(Enum(FavoriteType), nullable=False)
    character_id: Mapped[Optional[int]] = mapped_column(ForeignKey("characters.id"))
    planet_id: Mapped[Optional[int]] = mapped_column(ForeignKey("planets.id"))

    user: Mapped["User"] = relationship(back_populates="favorites")
    character: Mapped[Optional["Character"]] = relationship(back_populates="favorites")
    planet: Mapped[Optional["Planet"]] = relationship(back_populates="favorites")

    def serialize(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "favorite_type": self.favorite_type.value,
            "character": self.character.serialize() if self.character else None,
            "planet": self.planet.serialize() if self.planet else None
        }
    
    def serialize_basic(self):
        return {
            "id": self.id,
            "favorite_type": self.favorite_type.value,
            "character_id": self.character_id,
            "planet_id": self.planet_id
        }
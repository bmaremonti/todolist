# # File: app/models/user.py
# from sqlalchemy import String
# from sqlalchemy.orm import Mapped, mapped_column, relationship
# from app.extensions import db


# class Utente(db.Model):
#     __tablename__ = "utenti"

#     id: Mapped[int] = mapped_column(primary_key=True)
#     username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
#     email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)

#     # Relazione 1-N: un Utente ha molti Task
#     tasks: Mapped[list["Task"]] = relationship(
#         back_populates="autore",
#         cascade="all, delete-orphan",
#     )
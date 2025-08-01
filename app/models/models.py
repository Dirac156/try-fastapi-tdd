"""
This module is used to define the models for the database.
"""

from sqlalchemy import Column, Integer

from app.core.database import Base


class Category(Base):
    """
    This model is used to define the category table.
    """

    __tablename__ = "category"

    id = Column(Integer, primary_key=True, index=True)

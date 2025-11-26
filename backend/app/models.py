from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Table
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

# Tabla intermedia para la relación muchos a muchos entre tecnologías y características
technology_characteristics = Table(
    'technology_characteristics',
    Base.metadata,
    Column('technology_id', Integer, ForeignKey('technologies.id')),
    Column('characteristic_id', Integer, ForeignKey('characteristics.id')),
    Column('value', Boolean),  # True o False para la característica
    Column('reason', String, nullable=True)  # Justificación del por qué es V o F
)


class Technology(Base):
    __tablename__ = 'technologies'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String)
    category = Column(String)  # lenguaje, framework, herramienta, etc.

    characteristics = relationship(
        'Characteristic',
        secondary=technology_characteristics,
        back_populates='technologies'
    )


class Characteristic(Base):
    __tablename__ = 'characteristics'

    id = Column(Integer, primary_key=True, index=True)
    question = Column(String, unique=True)
    category = Column(String)  # tipo de pregunta
    description = Column(String, nullable=True)  # descripción/tooltip para términos técnicos

    technologies = relationship(
        'Technology',
        secondary=technology_characteristics,
        back_populates='characteristics'
    )


class GameSession(Base):
    __tablename__ = 'game_sessions'

    id = Column(Integer, primary_key=True, index=True)
    current_question_id = Column(Integer, ForeignKey('characteristics.id'), nullable=True)
    answers = Column(String)  # JSON string con las respuestas
    possible_technologies = Column(String)  # JSON string con tecnologías posibles
    status = Column(String)  # active, won, lost

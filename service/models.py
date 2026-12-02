# from sqlalchemy impo
import logging
from flask_sqlalchemy import SQLAlchemy
from service import app
from datetime import datetime
from sqlalchemy import func

logger = logging.getLogger('flask.app')

db = SQLAlchemy(app)

class DataValidationError(Exception):
    """Used for an data validation errors when deserializing"""

class PersistentBase:
    """Base class added persistent methods"""
    def __init__(self):
        self.id = None  # pylint: disable=invalid-name

    @classmethod
    def init_db(cls, app):
        """Initializes the database session"""
        logger.info("Initializing database")
        cls.app = app
        # This is where we initialize SQLAlchemy from the Flask app
        db.init_app(app)
        with app.app_context():
            db.create_all()
        # app.app_context().push()
        # db.create_all()  # make our sqlalchemy tables

    def create(self):
        """
        Creates a LED to the database
        """
        self.id = None  # id must be none to generate next primary key
        db.session.add(self)
        db.session.commit()
        logger.info("Creating sensor %d", self.id)
    
    def update(self):
        """
        Updates a LED to the database
        """
        logger.info("Updating sensor %d", self.id)
        db.session.commit()
    
    def delete(self):
        """Removes a LED from the data store"""
        logger.info("Deleting %d", self.id)
        db.session.delete(self)
        db.session.commit()

    @classmethod
    def all(cls):
        """Returns all of the records in the database"""
        logger.info("Processing all records")
        return cls.query.all()
    
    @classmethod
    def find(cls, id):
        """Find led instance by id"""
        return cls.query.get(id)
    
    @classmethod
    def get_by_batch(cls, batch_number):
        """
        Mengambil semua data sensor berdasarkan nomor batch tertentu,
        diurutkan dari menit/waktu pertama sampai terakhir.
        """
        return cls.query.filter_by(batch=batch_number).order_by(cls.id.asc()).all()

class Sensor(db.Model, PersistentBase):
    """class that represent sensor table"""
    app = None
    __tablename__ = 'sensors'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    tds = db.Column(db.Float, nullable=False)
    temperature = db.Column(db.Float, nullable=False)
    batch = db.Column(db.Integer, nullable=False)
    minute = db.Column(db.Integer, nullable=False, server_default='0')
    created_at = db.Column(db.DateTime, server_default=func.now(), nullable=False)

    def serialize(self):
        """Serializes a LED into a dictionary"""
        return {
            'id': self.id,
            'batch': self.batch,
            'minute': self.minute,
            'tds': self.tds,
            'temperature': self.temperature 
        }
    
    def to_str(self):
        return str(self.serialize())
    
    def deserialize(self, data):
        """
        Deserializes a sensor data from a dictionary

        Args:
            data (dict): A dictionary containing the resource data
        """
        try:
            self.tds = data["tds"]
            self.temperature = data["temperature"]
            self.batch = data["batch"]
            self.minute = data.get("minute")

        except KeyError as error:
            raise DataValidationError("Invalid Account: missing " + error.args[0]) from error
        except TypeError as error:
            raise DataValidationError(
                "Invalid Account: body of request contained "
                "bad or no data - " + error.args[0]
            ) from error
        return self

def init_db(app):
    Sensor.init_db(app)
    
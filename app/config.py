# flask-api-boilerplate/app/config.py
import os

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'a_very_secret_key_for_dev')
    # In a real app, you'd configure a database here
    # SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///app.db')
    # SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    DEBUG = True
    ENV = 'development'

class ProductionConfig(Config):
    DEBUG = False
    ENV = 'production'

# Map config names to classes
config_by_name = dict(
    development=DevelopmentConfig,
    production=ProductionConfig
)

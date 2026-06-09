"""
Configuration management for PPIC
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application configuration"""

    # API Keys
    OANDA_API_KEY = os.getenv('OANDA_API_KEY', '')
    OANDA_ACCOUNT_ID = os.getenv('OANDA_ACCOUNT_ID', '')
    ALPHA_VANTAGE_KEY = os.getenv('ALPHA_VANTAGE_KEY', '')
    BINANCE_API_KEY = os.getenv('BINANCE_API_KEY', '')
    BINANCE_SECRET_KEY = os.getenv('BINANCE_SECRET_KEY', '')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')

    # MetaTrader Configuration
    METATRADER_LOGIN = os.getenv('METATRADER_LOGIN', '')
    METATRADER_PASSWORD = os.getenv('METATRADER_PASSWORD', '')
    METATRADER_SERVER = os.getenv('METATRADER_SERVER', '')

    # Trading Configuration
    DEFAULT_TIMEFRAME = os.getenv('DEFAULT_TIMEFRAME', '1h')
    DEFAULT_CURRENCY_PAIRS = os.getenv(
        'DEFAULT_CURRENCY_PAIRS',
        'EURUSD,GBPUSD,USDJPY'
    ).split(',')
    ALERT_EMAIL = os.getenv('ALERT_EMAIL', '')

    # AI Configuration
    AI_MODEL = os.getenv('AI_MODEL', 'gpt-4')

    # Data Sources
    DATA_SOURCES = {
        'oanda': OANDA_API_KEY != '',
        'alpha_vantage': ALPHA_VANTAGE_KEY != '',
        'binance': BINANCE_API_KEY != '',
        'metatrader': METATRADER_LOGIN != '',
    }

    @classmethod
    def get_active_sources(cls):
        """Get list of configured data sources"""
        return [source for source, active in cls.DATA_SOURCES.items() if active]

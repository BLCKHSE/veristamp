from functools import lru_cache
from os import getenv
from typing import cast, get_args

from pydantic_settings import BaseSettings

from dtos.literals import Environment

@lru_cache
def get_settings():
    return Settings()

class Settings(BaseSettings):
    '''App configs/settings'''
    
    ENVIRONMENT: Environment = cast(
        Environment,
        getenv('ENVIRONMENT', 'DEVELOPMENT') 
        if getenv('ENVIRONMENT', 'DEVELOPMENT') not in get_args(Environment) 
        else 'DEVELOPMENT'
    )

    # STORAGE
    LOG_DIR: str = '.logs'

"""
Config Package
This package handles the configuration and environment settings 
for the Dire-Wolf AI Assistant.
"""

from .settings import settings

# This allows you to control what 'from config import *' does
__all__ = ["settings"]

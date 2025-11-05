"""
namedb - Brazilian Name Generator

A Python library for generating realistic Brazilian full names based on
IBGE (Instituto Brasileiro de Geografia e Estatística) frequency data.
"""

from .generator import generate_names, NameGenerator

__version__ = "0.1.0"
__all__ = ["generate_names", "NameGenerator"]

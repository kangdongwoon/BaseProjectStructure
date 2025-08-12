#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Base Project Structure - Source Package
"""

__version__ = "1.0.0"
__author__ = "Base Project Structure Team"
__description__ = "대규모 SW 프로젝트의 기준 구조"

from . import main
from . import interface
from . import function1

__all__ = ["main", "interface", "function1"]

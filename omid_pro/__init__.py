"""Omid Fetch System | سیستم واکشی امید.

Layering (bottom → top):

  common      constants, paths, optional native bindings
  models      domain data and settings
  storage     SQLite + logger
  automation  window control and workflow engine
  theme       pure visual language (no automation dependency)
  widgets     reusable UI pieces
  main_window composed shell (engine + widgets)
  studio_*    Aurora UI shell
  app         process entry (login → studio)
  auth/login  credential gate
"""

from .common import APP_NAME, APP_VERSION

__all__ = ["APP_NAME", "APP_VERSION"]

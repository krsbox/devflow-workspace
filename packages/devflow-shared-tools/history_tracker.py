#!/usr/bin/env python3
"""
History Tracker

This module provides a centralized way to log events to the knowledge base.
"""

from pathlib import Path
from tinydb import TinyDB
from devflow_shared_tools.knowledge_base_schema import Event, EventType

class HistoryTracker:
    """
    A class to log events to the knowledge base.
    """

    def __init__(self, db_path: Path):
        """
        Initializes the HistoryTracker.

        Args:
            db_path: The path to the TinyDB database file.
        """
        self.db = TinyDB(db_path)

    def log_event(self, event_type: EventType, data: dict) -> None:
        """
        Logs an event to the knowledge base.

        Args:
            event_type: The type of the event.
            data: The data associated with the event.
        """
        event = Event(type=event_type, data=data)
        self.db.insert(event.dict())

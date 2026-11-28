"""
The Statement: 
Create a custom exception class PipelineExecutionError that accepts 
    an error message, 
    a stage name (str), 
    and an execution context (dict). 
Override __init__ or 
add a method to_json(self) -> str that serializes the error message, stage, context, and 
current ISO timestamp into a valid JSON string.
"""

import json
from datetime import datetime, timezone

class PipelineExecutionError(Exception):
    def __init__(self, message: str, stage: str, context: dict):
        super().__init__(message)
        self.message = message
        self.stage = stage
        self.context = context
        self.timestamp = datetime.now(timezone.utc).isoformat()

    def to_json(self) -> str:
        pass
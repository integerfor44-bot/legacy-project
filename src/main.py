#!/usr/bin/env python3
"""
Legacy System Core Module
Author: dev_team
Created: 2022
"""
import os
import sys
import json
from typing import Dict, List, Optional

class DataProcessor:
    def __init__(self, config_path: str):
        self.config = self.load_config(config_path)
    
    def load_config(self, path: str) -> Dict:
        with open(path, 'r') as f:
            return json.load(f)
    
    def process(self, data: List) -> List:
        return [item for item in data if item is not None]

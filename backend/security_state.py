import time

USER_PROFILES = {}
USER_SESSIONS = {}
USER_RISK = {}        # cumulative risk per user
USER_LOCATIONS = {}  # last known location + timestamp
MAX_SEQUENCE = 10

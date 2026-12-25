"""Scope clearance to the actual audio bytes and recorded permission."""
from hashlib import sha256
USER='USER-VERIFIED AND APPROVED FOR EPISODE USE'
INDEPENDENT='INDEPENDENTLY VERIFIED'
UNKNOWN='UNVERIFIED'
RESTRICTED='KNOWN USAGE RESTRICTION'
def allowed(entry,episode,path):
    if entry.get('conflict') or entry.get('status') not in (USER,INDEPENDENT):
        return False
    if entry.get('episode')!=episode or not entry.get('evidence'):
        return False
    return entry.get('sha256')==sha256(path.read_bytes()).hexdigest()

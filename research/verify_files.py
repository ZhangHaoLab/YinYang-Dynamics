"""Check all unmodified research files from the distributed archive."""
from pathlib import Path
import hashlib
base=Path(__file__).resolve().parent
items=(base/'SHA256SUMS.txt').read_text().splitlines()
for row in items:
    expected,name=row.split('  ',1)
    if hashlib.sha256((base/name).read_bytes()).hexdigest()!=expected:
        raise ValueError('Changed file: '+name)
print(len(items),'research files verified.')

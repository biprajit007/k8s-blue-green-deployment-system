from pathlib import Path
import sys
color = sys.argv[1] if len(sys.argv) > 1 else 'blue'
out = Path(__file__).resolve().parents[1] / 'state' / 'active_release.txt'
out.parent.mkdir(exist_ok=True)
out.write_text(color)
print({'active_release': color})

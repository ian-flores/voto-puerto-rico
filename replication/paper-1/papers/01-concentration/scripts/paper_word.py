from pathlib import Path
from publishing import word
base=Path('public/research')
word(base/'paper.html',base/'paper1',1)

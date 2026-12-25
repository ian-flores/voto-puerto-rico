"""Optional refresh of the published municipal tabulation, separate from the precinct inputs."""

import hashlib
import pandas as pd
import requests
from bs4 import BeautifulSoup

url = "https://electionspuertorico.org/cgi-bin/eventos.cgi?evento=2012&voto=g"
if __name__ == "__main__":
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    page = BeautifulSoup(r.content, "html.parser")
    rows = []
    cols = ["PPD", "PNP", "PIP", "PPT", "MUS", "PPR", "other", "blank", "null", "total"]
    for tr in page.select("tr"):
        cells = [
            " ".join(td.stripped_strings)
            for td in tr.find_all(["td", "th"], recursive=False)
        ]
        if len(cells) != 20:
            continue
        rows.append(
            [
                cells[0],
                *[int(cells[j].replace(",", "")) for j in [*range(1, 18, 2), 19]],
            ]
        )
    d = pd.DataFrame(rows, columns=["name", *cols])
    assert len(d) == 79 and d.name.iloc[-1].startswith("Total")
    assert (d[cols].iloc[:-1].sum() == d[cols].iloc[-1]).all()
    assert (d[cols[:-1]].sum(axis=1) == d.total).all()
    print("Municipal table SHA-256", hashlib.sha256(r.content).hexdigest())
    d.iloc[:-1].assign(source=url).to_csv(
        "public/research/paper1/published-2012.csv", index=False
    )

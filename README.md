# Voto PR

Three papers and four short films about Puerto Rico’s elections for governor, by Ian Flores Siaca.

**[Read the papers and watch the films](https://ian-flores.github.io/voto-puerto-rico/)**

| Paper | PDF | Code and data |
| --- | --- | --- |
| 1. When the leading pair changes in Puerto Rico’s gubernatorial elections, 2004–2024 | [Article](docs/papers/paper-1-article.pdf), [appendix](docs/papers/paper-1-appendix.pdf) | [replication/paper-1](replication/paper-1) |
| 2. Who Gets Left Off the Map? Geographic Selection in Panels of Stable Precincts | [Article](docs/papers/paper-2-article.pdf), [appendix](docs/papers/paper-2-appendix.pdf) | [replication/paper-2](replication/paper-2) |
| 3. From places to voters? How large must local differences be to explain an election? | [Article](docs/papers/paper-3-article.pdf), [appendix](docs/papers/paper-3-appendix.pdf) | [replication/paper-3](replication/paper-3) |

The papers are preprints and have not been peer reviewed.

## Preview and test the site

The site in `docs/` runs as static files on GitHub Pages. The local server supports seeking in the films. From the repository root, use Node.js 22 and run

```sh
npm ci
npm run dev
```

Open the loopback address printed by the server. Run `npm test` with Google Chrome installed. The smoke test starts its own local server and checks all 468 municipality and year combinations, map interactions, film playback and captions, and the PDF reader. It also runs automated accessibility checks with axe.

After GitHub Pages deploys, run `npm test -- --live` to check the published site. Both runs test caption placement on phones and simulate interrupted PDF downloads in the test browser.

See [the editing guide](films-src/README.md) to change a caption or rebuild a film.

## Reproduce the results

Each folder in `replication` stands alone and runs offline once its packages are installed. Use Python 3.12. For Paper 1:

```sh
cd replication/paper-1
sha256sum -c SHA256SUMS        # on a Mac, shasum -a 256 -c SHA256SUMS
python3.12 -m venv ../../.venv && source ../../.venv/bin/activate
python -m pip install -r papers/01-concentration/environment.txt
python tools/study.py
```

For the other papers, use these folders and package lists. Install each paper's packages before running it.

| Paper | Folder | Packages | Guide |
| --- | --- | --- | --- |
| 2 | `replication/paper-2` | `papers/02-selection/environment.txt` | [README](replication/paper-2/papers/02-selection/README.md) |
| 3 | `replication/paper-3` | `papers/03-inference/environment.txt` | [README](replication/paper-3/papers/03-inference/README.md) |

Check the checksums before the first run, because a run rewrites figures and documents. Paper 3's standard run reads stored Bayesian fits. Its guide gives the slower commands that refit the models.

Each folder also holds an earlier, longer working paper (v1.2.1), which the scripts rebuild. The PDFs in the table above are the current versions. Guides written for the working papers sometimes mention journal tables, which are the tables in the current articles.

## Data

Election returns come from [Elecciones en Puerto Rico](https://electionspuertorico.org/) and the Comisión Estatal de Elecciones. Demographic and boundary data come from the U.S. Census Bureau. Papers 2 and 3 also use American precinct files and surveys, cited in each article. The World Values Survey does not allow redistribution, so Paper 3 includes only estimates from it and the code that produces them. 

## License

The papers, films, figures, website and code are © 2026 Ian Flores Siaca, licensed under [CC BY 4.0](LICENSE). You may share and adapt them, including commercially, if you give credit, link to the license and note any changes.

The license does not cover material from others. Election returns, Census files, precinct files and survey responses keep the terms of their sources. The website in `docs` uses [PDF.js](docs/pdfjs/LICENSE) and the fonts [Fraunces](docs/fonts/fraunces-OFL.txt) and [Hanken Grotesk](docs/fonts/hanken-OFL.txt), under their own licenses.

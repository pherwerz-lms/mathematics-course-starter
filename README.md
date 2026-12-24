# Mathematics for machine learning: the course folder

These files belong to the course "Mathematics for machine learning" by pherwerz.

| File or folder | What it is for |
| --- | --- |
| `compose.yaml` | starts the notebook: `docker compose up -d`, then `docker compose logs notebook` for the address, and `docker compose down` to stop |
| `Dockerfile`, `requirements.txt` | the recipe for the image, the same as in Data analysis with Python: Python 3.13, JupyterLab, NumPy, pandas, Matplotlib and scikit-learn, all with exact versions |
| `data/` | the data of the lessons and practices. The notebook can read them, and cannot change them |
| `data/project/` | the two files of the project |
| `project/` | the template for your project, and a small program that looks it over before you hand it in |
| `SHA256SUMS.txt` | the fingerprints of the data files. `sha256sum -c SHA256SUMS.txt` shows whether one was changed |

Keep your own notebooks in this folder, beside `compose.yaml`. The lesson "Setting up: the notebook, and NumPy again" explains each step.

All data are made up for the course. No row is a measurement.

## Licence

The code and the invented data in this repository are under the MIT licence: see `LICENSE`. You may copy, change and publish them, as long as the notice stays.

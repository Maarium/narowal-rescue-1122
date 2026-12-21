# Ubuntu and VS Code

Open the project folder containing `analyze.py`. On Ubuntu, open a terminal there and run

```bash
python3 --version
bash start.sh
```

Use Python 3.10 or later. The first run needs internet access to the linked dataset mirror. The launcher writes a local `system-specs.txt`, runs the study and starts VS Code if its command is available. If the editor does not open, use **File → Open Folder**. Review the folder before enabling tasks.

| Task | VS Code | Terminal |
| --- | --- | --- |
| Full study | Ctrl+Shift+B | `python3 analyze.py` |
| Tests | Tasks → Run Test Task in the command palette | `python3 -m unittest discover -s tests -v` |
| Machine report | Terminal → Run Task → Check system specifications | `bash start.sh --specs` |

Open `README.md` and press Ctrl+Shift+V for the rendered report. If a source file differs from the expected digest, move the edited copy outside the project and rerun the analysis. Never substitute private dispatch data for a public source.

## Optional Pakistan map inspection

Install the tools only if needed. Replace the map path below with the file on the local computer.

```bash
sudo apt update
sudo apt install osmium-tool gdal-bin file
bash check.sh "$HOME/Downloads/pakistan-latest.osm.pbf" > report.txt
```

The OSM check scans the country file twice and can take several minutes. A Narowal name match does not establish district or road coverage. Verify the administrative boundary, connected vehicle routes, one-way rules and missing roads before estimating any travel times. Neither mapping nor incident data are required by the district study.

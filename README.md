# NPTracker

Unofficial snapshot tracking, player analytics, and territorial visualization for Neptune's Pride (NP4).

## Quick start

1. Install Python 3.9+ and run `python -m pip install -r requirements.txt`.
2. Copy `np_config.example.json` to `np_config.json`. Enter your own numeric game ID and API code. Never publish this file.
3. Run `python np_collect.py` to save a snapshot. Repeat later, or schedule this command with Windows Task Scheduler (or cron on a machine that is running).
4. Launch `jupyter notebook` in the repository directory, open `NPTracker.ipynb`, and Run All. Alternatively set `FETCH_LATEST = True` in the notebook to collect manually.

Existing same-game raw JSON snapshots can be copied into `neptune_pride/<game_id>/snapshots/` without renaming. The dashboard compares the latest two snapshots, sorted by tick and timestamp. A single snapshot provides a baseline. Outputs are `results/player_overview.html` (sortable offline) and `results/galaxy_map.png` under the game folder.

## Configuration

All display settings are optional. `map.flip_vertical`: `"auto"` places the viewing player's territory below the galaxy centroid, or use `true`/`false` for a fixed vertical reflection. `map.flip_horizontal`: `true`/`false` independently mirrors horizontally. Fix both for consistent orientation across time. Marker positions are not displaced. Figure width/height are in inches; line widths are maxima in points. `highlight_ownership_changes` enables larger hollow outlines (old owner inside, new owner outside); `show_star_names` enables labels which may overlap. `player_colors` optionally overrides numeric API color IDs using hex colors. Shape and color IDs share one mapping between map and table; mappings are screenshot-derived approximations, not verified across versions. Close or coincident stars can limit readability.

`dashboard.default_sort` accepts a column title, `sort_descending` controls initial direction, `increase_color` and `decrease_color` accept color strings, and `show_zero_change` toggles zero deltas. All available technology levels are shown; opponents' private research progress is not inferred. Open the HTML directly if notebook scripts are blocked.

## Privacy and limitations

Keep API codes and live snapshots private. Use the API within the game's rules and rate limits. Scheduled collection requires a running, connected machine. The tool is unofficial and not affiliated with Iron Helmet. NP4 compatibility is based on a sample snapshot; other versions and live API access have not been validated in this release. Snapshot differences show observed endpoints, not every intervening event.

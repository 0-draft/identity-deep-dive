# &lt;Track Name&gt; Deep Dive

Automated monitoring and deep-dive workspace for **&lt;Track Name&gt;**.

## Purpose

- Continuously collect signals from primary sources.
- Detect meaningful changes (draft revisions, repo activity, mailing-list trends).
- Prioritize deep-dive candidates with reproducible scoring.
- Generate daily and weekly Markdown reports.

## Sources

Configured in `config/sources.yaml`. Add the upstream URLs and tracked repositories you want to watch.

## Usage

```bash
python3 -m venv .venv
source .venv/bin/activate
make install
make update     # collect + normalize + score + report-daily + prune
make weekly     # collect + normalize + score + report-weekly + prune
```

Individual stages: `make collect`, `make normalize`, `make score`, `make report-daily`, `make report-weekly`, `make prune`.

## Automation

The repo-root `.github/workflows/{daily-update,weekly-digest}.yml` files run `make update` / `make weekly` per track via a `matrix.track` list. Add this track's directory name to that list to wire it into CI.

## Notes

- Retention policy: `make prune` (auto-invoked by `update` / `weekly`) keeps only the latest report and snapshot per category. Use git history for older state.
- Set `GITHUB_TOKEN` (or `GH_TOKEN`) to avoid rate limits on GitHub fetches.

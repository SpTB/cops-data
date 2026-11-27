# cops-data

Raw data generated with `cops-task`, for analysis in the separate
`cops-analysis` repository. Analysis code and generated reports belong in those
separate projects and result folders.

## Current human test-data snapshot

The 2026-11-27 snapshot copies the complete contents of the existing OneDrive
`cops_project/data/human` folder:

- `data/human/t001/`
- `data/human/t002/`
- `data/human/t004/`, preserving its dated folders, `experimental` task files,
  calibrations, practice files, and EDF companions
- `data/human/t004.7z`, retained as received

All original filenames and relative paths are preserved, including duplicate
copies and the archive. Nothing was extracted, deduplicated, filtered, or
modified. The OneDrive originals remain the source of this snapshot.

The copy manifest in `manifests/` records the source, file sizes, and SHA-256
hashes. Run this with Python 3.11+ from the repository root to verify every copied file:

```powershell
python verify_data.py
```

Raw files under `data/human/` are versioned with **Git LFS**. Git stores small
pointers in its history; Git LFS stores the original file contents. Git LFS is
required when cloning or checking out this data. Keep raw recordings unchanged;
add corrections, exclusions, and derived data through the analysis workflow.

## Use with cops-analysis

For the human report pipeline, pass this repository as `project_root`. Keep
reports outside this data repository:

```python
from pathlib import Path
from human.report_pipeline import generate_report

home = Path.home()
report = generate_report(
    't004',
    project_root=home / 'Documents/cops-data',
    output_dir=(home / 'OneDrive - National Institutes of Health'
                / 'cops_project/output/human/reports'),
)
```

The report pipeline also mirrors results to
`Documents/cops-results/human/reports` by default. Existing report configuration
is unchanged by creating this repository.

Legacy notebooks that expect a data-root directory can use
`COPS_DATA_ROOT=.../Documents/cops-data/data`. For human reports, use the explicit
`project_root` argument above or set `COPS_PROJECT_ROOT` to this repository;
setting only `COPS_DATA_ROOT` can make discovery ambiguous when the OneDrive
project is also present.

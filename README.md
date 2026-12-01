# cops-data

Raw data generated with `cops-task`, for analysis in the separate
`cops-analysis` repository. Analysis code and generated reports belong in those
separate projects and result folders.

## Current human test-data snapshot (2026-12-01)

The snapshot now includes t001, t002, t004, **t005, t006 and t007**. Participant
folders preserve the received directory structure, task MAT files, calibration
companions, practice files, EDF companions and original received archives.
Every extracted t005-t007 file was checked byte-for-byte against its ZIP entry;
all files from the previous snapshot retain their original SHA-256 hashes.

After cloning or pulling, download Git LFS contents and verify the snapshot:

```powershell
git lfs install
git lfs pull
python verify_data.py
```

The default verifier uses `manifests/human-test-data_2026-12-01.json` and checks
all 122 raw files, including archives. It is read-only. Human report setup
instructions and dependencies are in the cops-analysis repository:
`human/setup_new_pc.pdf`, `human/SETUP_NEW_PC.txt`, and
`human/requirements-report.txt`. Generated fits and reports are separate from
this raw-data repository.

The available long t007 recording is the 18:12 run with targetRadiusDeg=2.
Its two completed end-of-session trials with empty native gaze are preserved
unchanged. The report pipeline keeps those records in QC/points summaries and
excludes unobserved two-target trials from model fitting.

## Earlier human test-data snapshot (2026-11-27)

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

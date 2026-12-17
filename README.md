# OpenMEAL
Open-source starter toolkit for Monitoring, Evaluation, Accountability & Learning (MEAL).

## Features
- Upload and inspect CSV datasets
- Flag missing values, exact duplicate rows, and repeated IDs
- Track indicator progress against targets
- Preview data and download CSV reports
- Includes synthetic sample data

## Quick start
Requires Python 3.10+.
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
On Windows activate with `.venv\\Scripts\\activate`.

## Data formats
Beneficiary CSV: any columns; optionally include `beneficiary_id`, `participant_id`, `record_id`, or `id`.
Indicator CSV: required columns `indicator`, `baseline`, `target`, `actual`; optional `unit`.

Progress is calculated as actual/target. This is a simple target-attainment ratio; confirm indicator direction and definitions before interpretation.

## Privacy and limitations
This is a local prototype, not a production MIS. It has no login, role permissions, encryption-at-rest, or audit trail. Use synthetic or anonymised data. Never commit identifiable or confidential beneficiary data to GitHub.

## Roadmap
- Configurable validation rules
- Excel import and richer report exports
- Accessible, keyboard-friendly UI
- Authentication, audit trail, and secure deployment
- Outcome measurement and feedback/accountability modules

## Contributing
See `CONTRIBUTING.md`. Issues and pull requests are welcome.
## License
MIT — see `LICENSE`.

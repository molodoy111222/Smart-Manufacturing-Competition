# External Tool Bridge Notes

## Why These Files Exist

This project now writes a local literature retrieval runner for arXiv and Springer, and keeps MinerU as the downstream PDF parsing bridge.

## Retrieval Sources

- arXiv: direct API search + PDF download
- Springer: API-assisted search when `SPRINGER_API_KEY` is configured, otherwise HTML search fallback

## Referenced External Parser

- mineru_convert: `D:\\Smart Manufacturing Competition\\Yu\\DownloadPDF\\mineru_convert.py`

## Generated Bridge Files

- `02_search/runtime/run_literature_pipeline.py`
- `02_search/runtime/run_ieee_pipeline.py`
- `03_papers/runtime/mineru_job.yaml`
- `03_papers/runtime/run_mineru_pipeline.py`

## Suggested Landing Zones

- PDFs: `C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research\03_papers\pdfs`
- metadata: `C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research\03_papers\metadata`
- parsed markdown: `C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research\03_papers\parsed_markdown`

## Environment

- Optional: set `SPRINGER_API_KEY` for better Springer metadata coverage.
- Required for parsing: keep `external_tools.mineru_convert` valid if you still use MinerU.

## Recommended Flow

1. Run the local literature runner to retrieve PDFs from arXiv and Springer.
2. Run MinerU on the downloaded PDFs and place markdown into `parsed_markdown/`.
3. Convert parsed markdown into note cards inside `04_reading/cards/`.

## Current Project

- project: fault-style-transfer-research
- domain: industrial systems, mechanical systems, cross-domain fault diagnosis

# External Tool Bridge Notes

## Why These Files Exist

The referenced downloader and MinerU scripts are useful, but they are currently standalone. This project writes bridge files so you can adapt them without touching the original scripts.

## Referenced Tools

- ieee_pipeline: `D:\\Smart Manufacturing Competition\\Yu\\DownloadPDF\\ieee_pipeline.py`
- config_ieee: `D:\\Smart Manufacturing Competition\\Yu\\DownloadPDF\\config_ieee.py`
- mineru_convert: `D:\\Smart Manufacturing Competition\\Yu\\DownloadPDF\\mineru_convert.py`

## Generated Bridge Files

- `02_search/runtime/ieee_runtime_config.py`
- `02_search/runtime/config_ieee.py`
- `02_search/runtime/run_ieee_pipeline.py`
- `03_papers/runtime/mineru_job.yaml`
- `03_papers/runtime/run_mineru_pipeline.py`

## Suggested Landing Zones

- PDFs: `C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research\03_papers\pdfs`
- metadata: `C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research\03_papers\metadata`
- parsed markdown: `C:\Code\Smart-Manufacturing-Competition\Miao\HR_research\projects\fault-style-transfer-research\03_papers\parsed_markdown`

## Recommended Adaptation

1. Use the generated IEEE runtime config as the term bucket reference.
2. Refactor or clone the downloader so it imports the runtime config instead of a fixed config file.
3. Run MinerU on the downloaded PDFs and place markdown into `parsed_markdown/`.
4. Convert parsed markdown into note cards inside `04_reading/cards/`.

## Current Project

- project: fault-style-transfer-research
- domain: power systems, industrial processes, mechanical systems

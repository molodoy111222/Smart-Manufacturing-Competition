# auto_ansys_llm

A minimal pipeline for:

1. Reading experiment descriptions
2. Extracting simulation parameters with DeepSeek
3. Validating the extracted parameters
4. Generating an ANSYS MAPDL macro
5. Solving the model with ANSYS MAPDL
6. Exporting result files and visualizations

## Current scope

This MVP currently supports:

- Uniaxial tensile/compression bar test
- Linear elastic static analysis
- 2-node bar model
- Nodal displacement output
- Simple derived strain/stress output
- Basic visualization

## Workflow

Experiment text -> DeepSeek -> JSON -> Validation -> ANSYS macro -> Solve -> CSV/JSON/PNG

## Notes

- This version uses ANSYS MAPDL as the backend.
- You need a working ANSYS MAPDL executable path.
- If ANSYS is not available yet, you can still run the extraction, validation, and macro generation steps.
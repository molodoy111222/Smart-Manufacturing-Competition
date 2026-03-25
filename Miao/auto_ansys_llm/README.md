# auto_ansys_llm

A template-based AI + ANSYS automation project.

## Workflow

Experiment text
-> DeepSeek extracts structured parameters
-> Router selects specimen template
-> Template generates ANSYS MAPDL macro
-> MAPDL solves the model
-> Python reads results
-> Visualizer generates ANSYS-style images

## Current supported templates

- 3D rectangular block tension/compression
- 3D cylinder tension/compression
- 3D plate with center hole tension

## Notes

- This project currently targets ANSYS MAPDL.
- The LLM is used for extraction and template routing support.
- Geometry generation is rule/template-based for stability.
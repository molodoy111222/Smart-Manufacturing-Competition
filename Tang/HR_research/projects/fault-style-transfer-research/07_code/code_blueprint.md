# Code Blueprint

## Project

- project_name: fault-style-transfer-research
- domain: power systems, industrial processes, mechanical systems
- initial_idea: Recovered from existing search buckets: power systems, industrial processes, mechanical systems, transfer learning, domain adaptation, cross-domain, deep learning, fault data generation

## Module Graph

### Module Responsibilities

- `data/preprocess.py`: load raw signals, resample them, slice windows, and build the time-frequency or waveform inputs used by downstream models.
- `data/dataset.py`: expose the source-domain, target-domain, and few-shot dataset splits with the labels and domain metadata needed by training and evaluation.
- `models/encoders.py`: define the content encoder and style encoder so the prototype keeps task-relevant fault cues separate from transfer-specific style factors.
- `models/generator.py`: implement the conditional generator that injects style codes into the content representation and outputs transferred samples.
- `models/discriminator.py`: implement the adversarial critic that distinguishes real target-style samples from generated samples and stabilizes the transfer objective.
- `models/classifier.py`: hold the downstream diagnosis head that measures whether generated samples improve target-task classification.
- `train/*.py`: orchestrate staged pretraining, adversarial joint training, and optional few-shot fine-tuning.
- `eval/*.py`: compute core transfer metrics, ablation results, and the report-ready tables or figures.

### Interfaces And Data Contracts

- Dataset items should at minimum carry `signal`, `label`, `domain_id`, and any split metadata needed to reproduce source-target transfer settings.
- The style encoder should return a fixed-width style vector plus any auxiliary statistics needed by the generator or regularizers.
- The generator interface should accept content features plus style codes and emit a generated sample whose shape matches the downstream discriminator and classifier expectations.
- Training modules should exchange a shared batch dictionary rather than ad-hoc tuples so new losses, logging fields, and ablation flags can be added without breaking every caller.
- Evaluation scripts should consume checkpoints, config files, and explicit split definitions and then write metrics to stable result directories under `07_code/prototype/outputs/`.

### Risks And Deferred Decisions

- The exact backbone depth, normalization strategy, and style-code dimension remain validation items and should stay configurable rather than hard-coded.
- If adversarial training is unstable, the prototype should allow simplified warm starts or a reduced-loss variant without rewriting the whole module graph.
- Dataset-specific preprocessing and transfer-pair definitions should live in config files so new public benchmarks can be swapped in with minimal code churn.

## Prototype File Tree

### Prototype Tree

```text
07_code/prototype/
  configs/
    default.yaml
    datasets.yaml
    ablations.yaml
  data/
    preprocess.py
    dataset.py
    splits.py
  models/
    encoders.py
    generator.py
    discriminator.py
    classifier.py
    losses.py
  train/
    pretrain.py
    train_gan.py
    finetune.py
    hooks.py
  eval/
    eval_metrics.py
    eval_ablation.py
    export_tables.py
  scripts/
    run_train.py
    run_eval.py
  outputs/
    checkpoints/
    metrics/
    figures/
```

### File Responsibilities

- `configs/default.yaml`: single source of truth for model width, loss weights, optimizer settings, and training-stage switches.
- `configs/datasets.yaml`: dataset roots, domain names, split identifiers, and few-shot episode settings.
- `data/preprocess.py`: signal normalization, resampling, spectrogram conversion, and any domain-specific preprocessing needed before batching.
- `data/splits.py`: reproducible source-target partition logic so experiments and tables can be regenerated exactly.
- `models/losses.py`: adversarial, reconstruction, content-consistency, style, and classification losses in one place so ablations can disable them cleanly.
- `train/hooks.py`: checkpoint naming, metric logging, early-stop conditions, and artifact export hooks shared across training stages.
- `eval/export_tables.py`: collect raw metrics and emit paper-ready summary tables or CSV files.

### Config And Artifact Anchors

- Training entry scripts should always accept a config path, an output directory, and a random seed so runs stay reproducible.
- Checkpoints should be saved under `outputs/checkpoints/<stage>/` with explicit filenames that encode dataset pair and seed.
- Metrics, confusion matrices, and ablation summaries should land under `outputs/metrics/` and `outputs/figures/` instead of being scattered across ad-hoc folders.

## Training Workflow

### Training Stages

1. Pretrain the content encoder and classifier on source-domain labeled data to establish a stable fault-diagnosis baseline before transfer.
2. Pretrain or warm-start the style encoder with condition labels, domain IDs, or reconstruction objectives so the generator receives a meaningful style signal.
3. Jointly train the generator, encoders, and discriminator with adversarial, content, style, and task losses while monitoring transfer stability and classifier utility.
4. Fine-tune the classifier with generated target-style samples plus any few-shot target labels if the adopted route includes low-label adaptation.
5. Run ablations that remove style injection, content preservation, or task-loss components one by one so the claimed gains remain attributable.

### Runtime Entry Points

- `python -m prototype.scripts.run_train --config configs/default.yaml --stage pretrain` should launch source-only encoder and classifier pretraining.
- `python -m prototype.scripts.run_train --config configs/default.yaml --stage gan` should launch the joint adversarial transfer stage.
- `python -m prototype.scripts.run_train --config configs/default.yaml --stage finetune` should launch the optional few-shot adaptation stage.
- Every stage should emit a resolved config snapshot, a seed record, and the selected dataset pair into the run directory before training starts.

### Logging Checkpoints And Failure Gates

- Log per-epoch task accuracy, adversarial losses, reconstruction or consistency losses, and any style-regularization terms so instability is diagnosable.
- Save both `last` and `best` checkpoints, and define `best` against the metric that matches the project claim rather than a generic training loss.
- Trigger an explicit warning or early stop when the discriminator saturates, generated samples collapse, or target-task performance regresses for multiple evaluations in a row.
- Export a compact run summary after each stage so later writing can recover the chosen configuration and artifact paths without re-reading raw logs.

## Evaluation Script Checklist

### Evaluation Scripts

- `scripts/run_eval.py`: evaluate the frozen checkpoint set against the declared source-target transfer tasks and write a run-level report.
- `eval/eval_metrics.py`: compute target accuracy, macro-F1, class-wise sensitivity, and any domain-gap indicators promised by the project.
- `eval/eval_ablation.py`: disable style injection, content constraints, adversarial loss terms, or few-shot adaptation modules one by one.
- `eval/export_tables.py`: aggregate per-run metrics into paper-ready CSV, Markdown, or figure inputs.

### Metrics And Tables

- Report the primary diagnosis metrics per transfer pair and per seed, not just a single pooled number.
- Preserve the exact baseline list, metric definitions, and table grouping so the writing stage can mirror the implementation faithfully.
- Where relevant, include confusion matrices, per-class recall, and robustness summaries that expose whether transfer helps minority or difficult fault categories.

### Ablations And Baselines

- Compare against source-only training, at least one standard domain adaptation baseline, and the full proposed generator-based method.
- Include ablations on style encoder usage, generator conditioning strategy, and few-shot support size if those pieces are central to the claim.
- Keep the evaluation checklist tied to explicit output files so each table or figure in the paper can be traced back to a script and artifact directory.

## Open Questions

- Final backbone depth and style-code dimension still need validation.
- Need to finalize the primary public datasets and source-target task splits.

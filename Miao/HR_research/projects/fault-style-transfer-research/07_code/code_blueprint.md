# Code Blueprint

## Project

- project_name: fault-style-transfer-research
- domain: power systems, industrial processes, mechanical systems
- initial_idea: Recovered from existing search buckets: power systems, industrial processes, mechanical systems, transfer learning, domain adaptation, cross-domain, deep learning, fault data generation

## Module Graph

- `data/preprocess` -> load raw signals, resample, slice windows, build time-frequency inputs
- `models/encoders` -> content encoder and style encoder
- `models/generator` -> conditional generator with style injection
- `models/discriminator` -> PatchGAN discriminator
- `train/train_gan.py` -> staged training for encoders, generator, discriminator, classifier
- `eval/eval_metrics.py` -> target-domain accuracy, macro-F1, ablation and few-shot protocol

## Prototype File Tree

```text
07_code/prototype/
  configs/
    default.yaml
  data/
    dataset.py
    preprocess.py
  models/
    encoders.py
    generator.py
    discriminator.py
    classifier.py
  train/
    pretrain.py
    train_gan.py
    finetune.py
  eval/
    eval_metrics.py
    eval_ablation.py
  scripts/
    run_train.py
    run_eval.py
```

## Training Workflow

1. Pretrain the content encoder and classifier on source-domain labeled data.
2. Pretrain or warm-start the style encoder with condition labels or domain IDs.
3. Jointly train the generator, encoders, and discriminator with adversarial, content, style, and task losses.
4. Fine-tune the classifier with generated target-style samples plus a few labeled target samples.

## Evaluation Script Checklist

- `run_train.py`: staged training entry point
- `eval_metrics.py`: target accuracy and macro-F1 on each transfer task
- `eval_ablation.py`: remove style/content/task constraints one by one
- `few_shot_protocol.yaml`: 1-shot / 3-shot / 5-shot experiment settings

## Open Questions

- Final backbone depth and style-code dimension still need validation.
- Need to finalize the primary public datasets and source-target task splits.

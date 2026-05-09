# Search Queries

## IEEE Buckets

- topic_terms: fault diagnosis, condition monitoring, industrial systems, mechanical systems, power systems, sensor networks
- task_terms: cross-domain, domain adaptation, few-shot learning, transfer learning, fault data generation
- method_terms: style transfer, domain adversarial training, feature alignment, deep learning, data augmentation
- exclusion_terms: software engineering, natural language processing, computer vision, medical imaging

## IEEE Query Shape

- format: `TOPIC_TERMS AND (CONTROL_TERMS AND METHOD_TERMS)`

## Source Queries

### ieee

- rationale: Primary engineering source; query follows IEEE bucket style: TOPIC AND (CONTROL AND METHOD).
- query: `("fault diagnosis" OR "condition monitoring" OR "industrial systems" OR "mechanical systems" OR "power systems" OR "sensor networks") AND ((cross-domain OR "domain adaptation" OR "few-shot learning" OR "transfer learning" OR "fault data generation") AND ("style transfer" OR "domain adversarial training" OR "feature alignment" OR "deep learning" OR "data augmentation")) NOT ("software engineering" OR "natural language processing" OR "computer vision" OR "medical imaging")`

### arxiv

- rationale: Planning-only reference at the moment; no runnable arXiv acquisition bridge is implemented yet.
- query: `("fault diagnosis" OR "condition monitoring" OR "industrial systems" OR "mechanical systems" OR "power systems" OR "sensor networks") AND ((cross-domain OR "domain adaptation" OR "few-shot learning" OR "transfer learning" OR "fault data generation") AND ("style transfer" OR "domain adversarial training" OR "feature alignment" OR "deep learning" OR "data augmentation")) NOT ("software engineering" OR "natural language processing" OR "computer vision" OR "medical imaging")`

### semantic_scholar

- rationale: Planning-only reference at the moment; no runnable Semantic Scholar bridge is implemented yet.
- query: `("fault diagnosis" OR "condition monitoring" OR "industrial systems" OR "mechanical systems" OR "power systems" OR "sensor networks") AND ((cross-domain OR "domain adaptation" OR "few-shot learning" OR "transfer learning" OR "fault data generation") AND ("style transfer" OR "domain adversarial training" OR "feature alignment" OR "deep learning" OR "data augmentation")) NOT ("software engineering" OR "natural language processing" OR "computer vision" OR "medical imaging")`

### crossref

- rationale: Planning-only reference at the moment; no runnable Crossref bridge is implemented yet.
- query: `("fault diagnosis" OR "condition monitoring" OR "industrial systems" OR "mechanical systems" OR "power systems" OR "sensor networks") AND ((cross-domain OR "domain adaptation" OR "few-shot learning" OR "transfer learning" OR "fault data generation") AND ("style transfer" OR "domain adversarial training" OR "feature alignment" OR "deep learning" OR "data augmentation")) NOT ("software engineering" OR "natural language processing" OR "computer vision" OR "medical imaging")`

## Reading Questions

- Which search terms should be refined first?
- Which papers are truly relevant to this direction?
- What is the most credible code MVP after reading the literature?
- Has a closely related problem formulation already been published?
- Which papers are the strongest evidence that this idea is or is not novel enough?
- What operating-condition transfer setup is used in the most relevant papers?
- What representations and constraints appear repeatedly in successful methods?
- What is the smallest code prototype that can validate the claim?

# Search Queries

## IEEE Buckets

- topic_terms: power systems, industrial processes, mechanical systems, fault diagnosis, condition monitoring, sensor networks
- task_terms: transfer learning, domain adaptation, cross-domain, few-shot learning
- method_terms: deep learning, fault data generation, style transfer, domain adversarial training, feature alignment
- exclusion_terms: software engineering, natural language processing, computer vision, medical imaging

## IEEE Query Shape

- format: `TOPIC_TERMS AND (CONTROL_TERMS AND METHOD_TERMS)`

## Source Queries

### ieee

- rationale: Primary engineering source; query follows IEEE bucket style: TOPIC AND (CONTROL AND METHOD).
- query: `("power systems" OR "industrial processes" OR "mechanical systems" OR "fault diagnosis" OR "condition monitoring" OR "sensor networks") AND (("transfer learning" OR "domain adaptation" OR cross-domain OR "few-shot learning") AND ("deep learning" OR "fault data generation" OR "style transfer" OR "domain adversarial training" OR "feature alignment")) NOT ("software engineering" OR "natural language processing" OR "computer vision" OR "medical imaging")`

### arxiv

- rationale: Planning-only reference at the moment; no runnable arXiv acquisition bridge is implemented yet.
- query: `("power systems" OR "industrial processes" OR "mechanical systems" OR "fault diagnosis" OR "condition monitoring" OR "sensor networks") AND (("transfer learning" OR "domain adaptation" OR cross-domain OR "few-shot learning") AND ("deep learning" OR "fault data generation" OR "style transfer" OR "domain adversarial training" OR "feature alignment")) NOT ("software engineering" OR "natural language processing" OR "computer vision" OR "medical imaging")`

### semantic_scholar

- rationale: Planning-only reference at the moment; no runnable Semantic Scholar bridge is implemented yet.
- query: `("power systems" OR "industrial processes" OR "mechanical systems" OR "fault diagnosis" OR "condition monitoring" OR "sensor networks") AND (("transfer learning" OR "domain adaptation" OR cross-domain OR "few-shot learning") AND ("deep learning" OR "fault data generation" OR "style transfer" OR "domain adversarial training" OR "feature alignment")) NOT ("software engineering" OR "natural language processing" OR "computer vision" OR "medical imaging")`

### crossref

- rationale: Planning-only reference at the moment; no runnable Crossref bridge is implemented yet.
- query: `("power systems" OR "industrial processes" OR "mechanical systems" OR "fault diagnosis" OR "condition monitoring" OR "sensor networks") AND (("transfer learning" OR "domain adaptation" OR cross-domain OR "few-shot learning") AND ("deep learning" OR "fault data generation" OR "style transfer" OR "domain adversarial training" OR "feature alignment")) NOT ("software engineering" OR "natural language processing" OR "computer vision" OR "medical imaging")`

## Reading Questions

- Which search terms should be refined first?
- Which papers are truly relevant to this direction?
- What is the most credible code MVP after reading the literature?
- Has a closely related problem formulation already been published?
- Which papers are the strongest evidence that this idea is or is not novel enough?
- What operating-condition transfer setup is used in the most relevant papers?
- What representations and constraints appear repeatedly in successful methods?
- What is the smallest code prototype that can validate the claim?

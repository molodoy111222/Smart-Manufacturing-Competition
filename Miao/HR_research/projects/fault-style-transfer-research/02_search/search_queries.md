# Search Queries

## Search Buckets

- topic_terms: fault diagnosis, condition monitoring, rotating machinery, mechanical systems, industrial systems, bearing fault diagnosis
- task_terms: cross-domain, domain adaptation, transfer learning, few-shot learning, operating condition variation
- method_terms: deep learning, style transfer, feature alignment, domain adversarial training, data augmentation, representation learning
- exclusion_terms: software engineering, natural language processing, medical, wearable health, clinical notes, computer vision

## Query Shape

- base format: `TOPIC_TERMS AND (CONTROL_TERMS AND METHOD_TERMS)`
- note: source-specific runners will reshape this into arXiv- or Springer-friendly retrieval queries.

## Source Queries

### arxiv

- rationale: Runnable source. Use the LLM-shaped term buckets to query arXiv and download openly accessible PDFs directly.
- query: `("fault diagnosis" OR "condition monitoring" OR "industrial systems" OR "mechanical systems" OR "rotating machinery" OR "bearing fault diagnosis") AND ((cross-domain OR "domain adaptation" OR "transfer learning" OR "few-shot learning" OR "operating condition variation") AND ("deep learning" OR "style transfer" OR "feature alignment" OR "domain adversarial training" OR "data augmentation")) NOT ("software engineering" OR "natural language processing" OR medical OR "wearable health" OR "clinical notes" OR "computer vision")`

### springer

- rationale: Runnable source. Prefer Springer pages with accessible PDF links, using the Springer API when an API key is configured.
- query: `("fault diagnosis" OR "condition monitoring" OR "industrial systems" OR "mechanical systems" OR "rotating machinery" OR "bearing fault diagnosis") AND ((cross-domain OR "domain adaptation" OR "transfer learning" OR "few-shot learning" OR "operating condition variation") AND ("deep learning" OR "style transfer" OR "feature alignment" OR "domain adversarial training" OR "data augmentation")) NOT ("software engineering" OR "natural language processing" OR medical OR "wearable health" OR "clinical notes" OR "computer vision")`

## Reading Questions

- Which search terms should be refined first?
- Which papers are truly relevant to this direction?
- What is the most credible code MVP after reading the literature?
- Has a closely related problem formulation already been published?
- Which papers are the strongest evidence that this idea is or is not novel enough?
- What operating-condition transfer setup is used in the most relevant papers?
- What representations and constraints appear repeatedly in successful methods?
- What is the smallest code prototype that can validate the claim?

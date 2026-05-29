# Search Queries

## Search Buckets

- topic_terms: fault diagnosis, bearing fault diagnosis, rotating machinery, condition monitoring
- task_terms: cross-condition diagnosis, domain adaptation, transfer learning, operating condition variation
- method_terms: style transfer, generative modeling, data augmentation, time-frequency analysis
- exclusion_terms: artistic style transfer, natural image generation, face generation, medical diagnosis, speech emotion recognition, sentiment analysis, object detection, autonomous driving

## Query Shape

- base format: `TOPIC_TERMS AND (CONTROL_TERMS AND METHOD_TERMS)`
- note: source-specific runners will reshape this into arXiv- or Springer-friendly retrieval queries.

## Source Queries

### arxiv

- rationale: Runnable source. Use the LLM-shaped term buckets to query arXiv and download openly accessible PDFs directly.
- query: `("fault diagnosis" OR "bearing fault diagnosis" OR "rotating machinery" OR "condition monitoring") AND (("cross-condition diagnosis" OR "domain adaptation" OR "transfer learning" OR "operating condition variation") AND ("style transfer" OR "generative modeling" OR "data augmentation" OR "time-frequency analysis")) NOT ("artistic style transfer" OR "natural image generation" OR "face generation" OR "medical diagnosis" OR "speech emotion recognition" OR "sentiment analysis" OR "object detection" OR "autonomous driving")`

### springer

- rationale: Runnable source. Prefer Springer pages with accessible PDF links, using the Springer API when an API key is configured.
- query: `("fault diagnosis" OR "bearing fault diagnosis" OR "rotating machinery" OR "condition monitoring") AND (("cross-condition diagnosis" OR "domain adaptation" OR "transfer learning" OR "operating condition variation") AND ("style transfer" OR "generative modeling" OR "data augmentation" OR "time-frequency analysis")) NOT ("artistic style transfer" OR "natural image generation" OR "face generation" OR "medical diagnosis" OR "speech emotion recognition" OR "sentiment analysis" OR "object detection" OR "autonomous driving")`

## Reading Questions

- Which search terms should be refined first?
- Which papers are truly relevant to this direction?
- What is the most credible code MVP after reading the literature?
- Has a closely related problem formulation already been published?
- Which papers are the strongest evidence that this idea is or is not novel enough?
- What operating-condition transfer setup is used in the most relevant papers?
- What representations and constraints appear repeatedly in successful methods?
- What is the smallest code prototype that can validate the claim?

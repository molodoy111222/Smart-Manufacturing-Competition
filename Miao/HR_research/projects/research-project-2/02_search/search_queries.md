# Search Queries

## Search Buckets

- topic_terms: bearing fault diagnosis, rotating machinery, mechanical fault detection, vibration signal analysis, rolling element bearings, aero-engine components
- task_terms: few-shot learning, variable operating conditions, domain adaptation, cross-domain transfer, small sample diagnosis
- method_terms: meta-transfer learning, channel attention mechanism, maximum mean discrepancy, time-frequency analysis, deep neural networks
- exclusion_terms: large-scale data, full supervision, single domain, traditional signal processing

## Query Shape

- base format: `TOPIC_TERMS AND (CONTROL_TERMS AND METHOD_TERMS)`
- note: source-specific runners will reshape this into arXiv- or Springer-friendly retrieval queries.

## Source Queries

### arxiv

- rationale: Runnable source. Use the LLM-shaped term buckets to query arXiv and download openly accessible PDFs directly.
- query: `("bearing fault diagnosis" OR "rotating machinery" OR "mechanical fault detection" OR "vibration signal analysis" OR "rolling element bearings" OR "aero-engine components") AND (("few-shot learning" OR "variable operating conditions" OR "domain adaptation" OR "cross-domain transfer" OR "small sample diagnosis") AND ("meta-transfer learning" OR "channel attention mechanism" OR "maximum mean discrepancy" OR "time-frequency analysis" OR "deep neural networks")) NOT ("large-scale data" OR "full supervision" OR "single domain" OR "traditional signal processing")`

### springer

- rationale: Runnable source. Prefer Springer pages with accessible PDF links, using the Springer API when an API key is configured.
- query: `("bearing fault diagnosis" OR "rotating machinery" OR "mechanical fault detection" OR "vibration signal analysis" OR "rolling element bearings" OR "aero-engine components") AND (("few-shot learning" OR "variable operating conditions" OR "domain adaptation" OR "cross-domain transfer" OR "small sample diagnosis") AND ("meta-transfer learning" OR "channel attention mechanism" OR "maximum mean discrepancy" OR "time-frequency analysis" OR "deep neural networks")) NOT ("large-scale data" OR "full supervision" OR "single domain" OR "traditional signal processing")`

## Reading Questions

- Has a closely related problem formulation already been published?
- Which papers are the strongest evidence that this idea is or is not novel enough?
- What operating-condition transfer setup is used in the most relevant papers?
- What representations and constraints appear repeatedly in successful methods?
- What is the smallest code prototype that can validate the claim?

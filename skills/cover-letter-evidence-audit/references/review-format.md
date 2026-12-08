# Draft review format

Supply a brief with `job.role`, `job.employer` and an `evidence` array of unique `id`, approved `sentence` and `source` strings. Give the auditor the draft context and an inventory of factual draft sentences.

```json
{
  "job": {"role": "Analyst", "employer": "Harbor Signal Studio"},
  "claims": [
    {"sentence": "I built a weekly support dashboard for four teams.", "evidence_id": "F1"},
    {"sentence": "I reduced escalations by 25%.", "evidence_id": null}
  ]
}
```

The check compares each supplied sentence literally after trimming outer whitespace. An altered number, responsibility or paraphrase under a known ID needs review. Compare the list with the full draft to assess completeness and read every source to confirm support. A match reports agreement with the approved inputs.

See [Harvard Mignone Center for Career Success](https://careerservices.fas.harvard.edu/ai-resumes-and-cover-letters/) for guidance on reviewing AI-assisted applications.

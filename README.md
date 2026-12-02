# Named in Passing: record set

This repository holds the coded record set behind the working paper *Named in Passing: Diathesis, Stress, and the Public Record of "AI Psychosis"* (Travis Gilly, Real Safety AI Foundation, 2026).

The record set codes 43 public records describing 40 adults whose delusional beliefs or psychotic or manic episodes were attributed, in whole or in part, to chatbot use: 10 court filings, 25 news features, 4 clinical case reports, and 4 first-person accounts. Each record is coded for the factors that the diathesis-stress model treats as relevant to psychotic and manic episodes, for how the record frames prior psychiatric history, and for whether the record weighs any named factor as a possible contributor.

## What the data are, and what they are not

The data describe what the published records say. A factor coded as absent is absent from the record, which is not evidence that it was absent from the person's life. A factor coded as present is evidence only that the record names it. Nothing here is a diagnosis, and nothing here disputes any person's account of their own suffering.

The record set is a purposive collection of what reached public view in English between late 2025 and November 2026. It is not a random sample and supports no claim about the incidence or causes of psychosis among chatbot users.

## Privacy rules applied

- People are identified only by initials, or by the handle or pen name under which they publish. No legal name a person has withheld appears here.
- Records about minors are excluded entirely and contribute to aggregate totals in the paper only.
- First-person accounts are paraphrased, not quoted. Where an author asked not to be quoted, that request is honored here and in the paper.
- Links point to the public sources the coding used. A factual error in how a record was coded will be corrected when it is shown.

## Files

| Path | Contents |
|---|---|
| `data/records.csv` | One row per record, all coded fields (spreadsheet form) |
| `data/records.jsonl` | The same records, one JSON object per line |
| `data/excluded_records.csv` | Records screened and excluded, each with its reason. Excluded records carry no names, initials, or docket numbers; records about minors appear as a count only |
| `scripts/tally.py` | Rebuilds the person-level counts reported in the paper's tables |
| `CODEBOOK.md` | Every field, its values, and the timing and tier rules |

## Reproducing the paper's counts

```
python scripts/tally.py
```

The script reads `data/records.jsonl`, links records to people through `person_key`, and prints the factor counts by person, the no-history framing table, and the genre table.

## Citation

Gilly, T. (2026). *Named in Passing: Diathesis, Stress, and the Public Record of "AI Psychosis"* [Working paper]. Real Safety AI Foundation. Record set: https://github.com/princesshobbes/named-in-passing-dataset

## License

The data in `data/` and the codebook are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (see `data/LICENSE.md`). The code in `scripts/` is licensed under the MIT License (see `LICENSE`). The public sources the records link to belong to their own publishers.

## Contact

Travis Gilly, Real Safety AI Foundation. t.gilly@ai-literacy-labs.org

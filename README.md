# Named in Passing: record set

This repository holds the coded record set behind the working paper *Named in Passing: Diathesis, Stress, and the Public Record of "AI Psychosis"* (Travis Gilly, Real Safety AI Foundation, 2026).

The record set codes 43 records, drawn from 28 public documents, that describe 40 adults whose delusional beliefs or psychotic or manic episodes were attributed, in whole or in part, to chatbot use: 10 court filings, 25 accounts from 10 news features, 4 clinical case reports, and 4 first-person accounts. The unit is one document's account of one person. Each record is coded for the factors that stress-vulnerability models treat as relevant to psychotic and manic episodes, for how the record frames prior psychiatric history, and for whether the record weighs any named factor as a possible contributor.

## What the data are, and what they are not

The data describe what the published records say. A factor coded as absent is absent from the record, which is not evidence that it was absent from the person's life. A factor coded as present is evidence only that the record names it. Nothing here is a diagnosis, and nothing here disputes any person's account of their own suffering.

The record set is a purposive collection of what reached public view between May 2025 and November 2026. It is not a random sample and supports no claim about the incidence or causes of psychosis among chatbot users.

## Privacy rules applied

- People are identified only by initials, or by the handle or pen name under which they publish. No legal name a person has withheld appears here.
- Records about minors are excluded and appear only as a count of items screened.
- Coded values quote short phrases from a record where a code depends on the wording. One author asked readers not to quote their account, and that account (R42) is paraphrased throughout.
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

## Corrections

December 22, 2026: every record was rechecked against its source, and 22 fields in 16 records were corrected. A factor is now coded only when the record states it about the person. Counts that changed:

| Count | Before | Now |
|---|---|---|
| People with any factor named | 33 of 40 | 31 of 40 |
| People with a first tier factor | 30 | 28 |
| People said to have no history, outright or by implication | 13 | 12 |
| Of those, people with a factor in the same record | 11 | 10 |
| Living alone, isolation, or relocation | 10 | 6 |
| Relationship strain | 8 | 6 |
| Job, study, or financial pressure | 7 | 6 |
| Sleep loss | 17 | 16 |

Notes in 16 records were also reworded for clarity. No code changed with them.

## Citation

Gilly, T. (2026). *Named in Passing: Diathesis, Stress, and the Public Record of "AI Psychosis"* [Working paper]. Real Safety AI Foundation. Record set: https://github.com/princesshobbes/named-in-passing-dataset

## License

The data in `data/` and the codebook are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (see `data/LICENSE.md`). The code in `scripts/` is licensed under the MIT License (see `LICENSE`). The public sources the records link to belong to their own publishers.

## Contact

Travis Gilly, Real Safety AI Foundation. t.gilly@ai-literacy-labs.org

# Codebook

Every coded value carries a pinpoint (paragraph, section, or passage) in the `pinpoints` field, so any value can be checked against its source.

## Identification fields

| Field | Meaning |
|---|---|
| `record_id` | Record identifier, R01 to R43, as used in the paper |
| `person_key` | Person identifier. Several records about one person share a key, so each person counts once per factor |
| `record_type` | Court filing, news feature, clinical case report, or first-person account, with detail |
| `venue` | Court and docket, outlet, journal, or platform |
| `date` | Date of the record (YYYY-MM or YYYY-MM-DD) |
| `initials` | Initials, or the handle or pen name the person publishes under |
| `link` | Public source used for the coding |
| `product` | Chatbot product the record names |

## History fields

| Field | Values |
|---|---|
| `no_history_framing` | How the record frames prior psychiatric history. `Y`: no history stated outright. `Implicit`: no history implied. `Partial`: no prior psychosis or mania, other history stated. `Silent`: silent on history. `N`: history stated. The text after the code quotes or paraphrases the passage |
| `prior_psych_in_record` | Any psychiatric history the record itself states |
| `documented_diagnosis` | Any diagnosis the record states. The paper does not report these in its body |

## Factor fields

Each factor field records whether the record names the factor and when. The factors are: `sleep`, `stimulant`, `cannabis`, `alcohol`, `other_substance` (other drugs and medications, including changes in psychiatric medication, which the tally counts separately), `bereavement`, `relationship_strain`, `job_financial`, `isolation_living_alone`, `physical_health`, and `other_stressor`. Undernutrition and weight loss are recorded in the field where the record names them and counted by the tally.

Each value begins with `Y` (named), `Partial`, or `N` / `N in record` (not named), followed by the timing and the passage. The tally script, not the raw value, settles how each person is counted. Timing words used in the values:

- **Preceding or during**: named as present before or during the episode. Counted.
- **History**: named only as earlier history. Counted, and reported separately in the paper's Table 1.
- **Consequence**: named only as a result of the chatbot use. Recorded and not counted, with one exception: sleep loss and undernutrition during the episode are always counted, in the second tier.
- **N in record**: the record does not name the factor.

## Tiers

- **First tier**: exposures, losses, strains, and history, which are not ordinarily read as features of the episode itself.
- **Second tier**: sleep loss and undernutrition during the episode, which may be causes, consequences, or early signs, and whose direction a public record cannot settle.

## Weighing and other fields

| Field | Meaning |
|---|---|
| `record_weighs_nonAI_factor` | Whether the record treats any named factor as a possible contributor: fully (`Y`, sometimes as a vulnerability the product exploited), partly (`Partial`), or not at all (`N`), with the passage |
| `general_section_vulnerability` | Whether the record contains general language about vulnerable users |
| `belief_release_documented` | Whether the record documents the person later setting the belief aside |
| `notes` | Inclusion rationale and coding notes |
| `pinpoints` | Locations in the source that support the coded values |

## Exclusions

Records about minors; suicide records without delusional content (these enter only the paper's secondary tally); suits brought on behalf of third parties harmed by the person described; complaints filed without counsel; accounts that family members or friends published about another person in their own publications; speculation about public figures; rewrites that add nothing to a coded original; and passing mentions of conspiracy belief with no delusional content. Each excluded record is listed in `data/excluded_records.csv` with its reason category.

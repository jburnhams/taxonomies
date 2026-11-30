# Visual taxonomy: harvest

**In one line**: the words visual-research uses for its concepts, with counts, grouped into synonym sets and homonyms (process step 3, first pass, faces area only); redone when a second area is written.

**In plain words**: before choosing any word we counted how often each candidate is used, which words name the same idea, and which word names more than one. The counts are the warrant each glossary entry will cite.

**How counted**: `grep -oi '<word>'` over the topic docs (`faces-*.md`), `design/faces/*.md`, the agenda and every source README at visual-research `809bbd5` (139,049 words). Counts are prefix counts (`restor`, `generat`, `calibrat`) and count every sense. The agenda is one author; the source READMEs carry the field's words.

## Counts (candidate words)

| Word | Uses | Note |
|---|---|---|
| face | 3,068 | a detected region, the person's face, a face crop, a face record in the store (homonym 5) |
| age | 1,511 | chronological, apparent, biological, estimated, target age (set 6) |
| photo / image | 848 / 714 | (set 5) |
| reference | 773 | another photo of the same person used as input; the ground truth of a full-reference metric (homonym 1) |
| identity | 694 | a person; a store record; an embedding's sense of "who" (set 3) |
| date / dating | 502 / 99 | capture date; scan date; birth date (set 7) |
| person | 476 | (set 3) |
| restor- | 414 | (set 1) |
| prior | 397 | a learned generative model; a Bayesian prior over dates (homonym 2) |
| scan | 315 | (set 5) |
| metric / eval / benchmark | 249 / 187 / 185 | `prompts` words (set 15) |
| quality | 246 | image quality; face-image quality for recognition; output realism (homonym 4) |
| embedding | 239 | (set 11) |
| degrad- | 234 | (set 13) |
| generat- | 220 | (set 2) |
| print | 208 | (set 5) |
| cluster | 207 | |
| target | 200 | target age; target image to restore; target person (homonym 6) |
| label | 196 | (set 12) |
| evidence | 170 | the agenda's evidence hierarchy; research evidence (homonym 3) |
| sibling / relative | 160 / 63 | hard negatives (set 14) |
| calibrat- | 160 | (set 10) |
| adapter / LoRA | 157 / 50 | (set 9) |
| copy | 144 | copy-paste (generators copying a reference) |
| token | 138 | (set 11) |
| region / mask | 136 / 114 | |
| trait | 129 | a visible distinctive feature (mole, scar) |
| consisten- | 120 | measurement consistency; identity consistency (homonym 7) |
| alignment / landmark / correspondence | 116 / 107 / 61 | (set 16) |
| hallucinat- | 106 | (set 8) |
| UV / atlas | 101 / 78 | |
| fidelity | 96 | pixel, identity, or faithfulness to evidence (homonym 8) |
| uncertaint- / confidence | 95 / 43 | (set 10) |
| blind | 92 | restoration without references or a known degradation |
| capture | 91 | (set 5) |
| review / suggest- / decision / assertion / hint | 86 / 41 / 25 / 29 / 7 | (set 12) |
| ageing / aging / re-ag- | 82 / 86 / 72 | British and American spellings; age transformation (set 2) |
| reconstruct- | 79 | a 3D fit; a restored photo; a composite portrait (homonym 9) |
| inferred / observed / transferred / synthesised | 73 / 34 / 9 / 44 | the agenda's evidence levels (set 8) |
| portrait / composite | 67 / 46 | (set 4) |
| negative | 66 | a film negative; a hard negative in recognition (homonym 10) |
| subject | 64 | the person in a photo; a test subject; a study participant |
| range | 61 | range space (DDNM); an age range (homonym 11) |
| super-resol- / enhanc- / upscal- | 47 / 22 / 18 | (set 1) |
| provenance | 44 | |
| prototype / centroid / template | 39 / 29 / 30 | (set 11); `template` is also a recognition template (several faces) |
| ground truth | 44 | (set 15) |
| chronological / apparent age / biological age | 31 / 19 / 9 | (set 6) |
| null space | 27 | (set 8) |
| exemplar | 7 | (set 1, alias of reference) |

## Synonym sets (several words, one concept)

1. **restoration**, enhancement, super-resolution, upscaling, face restoration, image restoration: improving an existing image. Super-resolution is the narrower "more pixels" case; "reconstruction" is sometimes used for it (homonym 9).
2. **generation**, synthesis, editing, age transformation, re-ageing, ageing, de-ageing: making new image content; re-ageing is generation conditioned on a target age.
3. **person**, identity, subject, individual, ID: the real human. "Identity" is also the face store's record (`identities`) and an embedding's notion of who; a person and their record need two words.
4. **portrait**, composite, canonical portrait, generated portrait, reconstruction: a new image of a person not copied from one photo.
5. **capture**, photo, image, picture, asset, scan, print, negative, derivative: the agenda separates the event of taking a photo (capture), its physical copies (print, negative), digitisations (scan) and files (asset). A clear split is needed, and it must hold for video frames later.
6. **chronological age**, real age, age; **apparent age**, perceived age; **biological age**: three constructs; "age" alone is ambiguous.
7. **capture date**, date taken, DateTimeOriginal; **scan date**, digitisation date; **birth date**: three dates in one record.
8. **observed / transferred / inferred / synthesised** detail; hallucination; unsupported detail; false detail; range part / null-space part; intrinsic / extrinsic hallucination (HalluGen): the evidence hierarchy and its neighbours.
9. **adapter**, LoRA, personal adapter, fine-tune, personalisation.
10. **calibration**, confidence, uncertainty, coverage, interval.
11. **embedding**, feature, token, template, prototype, centroid.
12. **assertion**, decision, label, annotation, hint, suggestion, verification, confirmation: what a person or a model says about a face or photo; the face store already uses decision, hint and suggestion.
13. **degradation**, damage, corruption, blur, grain, noise; blind (unknown degradation).
14. **hard negative**, sibling, relative, impostor, twin.
15. **metric**, benchmark, eval, protocol, ground truth, held-out: `prompts` and `voice` words; map, do not redefine.
16. **alignment**, landmark, correspondence, registration, UV mapping, warp.

## Homonyms (one word, several concepts)

1. **reference**: another photo of the same person used as input (R1) vs the ground-truth image a full-reference metric compares against vs a `voice` reference clip.
2. **prior**: a learned generative model's knowledge vs a Bayesian prior distribution (over dates, ages).
3. **evidence**: the agenda's evidence levels for pixels vs research evidence for a claim.
4. **quality**: image quality vs recognition quality of a face image (MagFace) vs output realism.
5. **face**: the region, the crop, the store's face record, the person's face.
6. **target**: target age vs target image vs target person.
7. **consistency**: measurement consistency (output re-degraded matches input) vs identity consistency across outputs.
8. **fidelity**: pixel agreement vs identity agreement vs faithfulness to evidence.
9. **reconstruction**: 3D face fit vs restored photo vs composite portrait vs the agenda's whole programme B.
10. **negative**: film negative vs a hard negative pair.
11. **range**: the range space of a linear degradation vs an age range.
12. **template**: a recognition template (several faces of one person) vs a prompt or item template in other domains.

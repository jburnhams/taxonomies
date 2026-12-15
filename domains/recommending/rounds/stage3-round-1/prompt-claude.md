# Rater prompt: recommending taxonomy, stage 3 (media), stage3-round-1

You are classifying 40 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repos they come from.

Each item is one decision, rule, fact or finding about a home app that keeps a library of videos and audiobooks and recommends from it. Columns: `id`, `item`, `from` (the document it comes from).

For every item, answer both questions with exactly one value each. If no value fits, still pick the closest one and write `unsure` plus a few words in the note column.

Rules:
- Classify what the item itself describes. If it names several things, classify the first one named.
- grain: the level of the thing the item is about. A rule about what a person does with one film, book or video is `media-work`. A statement about channels, authors or narrators is `creator`. About editions, recordings, translations or cuts is `work-version`. About series, seasons, playlists, themes or groups is `work-collection`. About chapters, scenes or segments inside one work is `work-part`.
- surface: the one screen the item is about (home page, up next, a related list on a work's own page, a creator's page, a theme's page, search, the list of what was started and not finished). A statement that holds for every screen, or names none, is `every-surface`.

Answer as CSV only, with this header and one row per item, in the items' order. Quote any note that contains a comma.

```
id,grain,surface,note
```

## The questions and their values

- **grain**: What level of thing does it name? Values: `creator`, `media-work`, `work-version`, `work-part`, `work-collection`
- **surface**: Which screen is it about? Values: `up-next`, `continue-list`, `every-surface`, `home-page`, `related-list`, `theme-page`, `search-results`, `creator-page`

## Definitions of the values

### up next (`up-next`)

- **Definition**: Up next is a surface value for the works offered beside or after the one playing.
- **Scope**: Includes series continuation and an exploratory bridge to another work.
- **Aliases**: next up, autoplay queue, what to watch next
- **Near miss**: Related list: offered about the work being looked at, not played.

### creator page (`creator-page`)

- **Definition**: Creator page is a surface value for one creator's own works, filtered strictly to them.
- **Scope**: Includes a channel page and an author's page.
- **Aliases**: channel page, author page
- **Near miss**: Theme page: a subject, not a maker.

### theme page (`theme-page`)

- **Definition**: Theme page is a surface value for works that belong to a subject or group, strictly or with a clearly labelled widening.
- **Scope**: Includes a group of videos and a genre shelf.
- **Aliases**: group page, topic page, genre page
- **Near miss**: Creator page: a maker, not a subject.

### part of a work (`work-part`)

- **Definition**: Part of a work is a grain value for a stretch inside one work: a chapter, a scene, a segment or a clip.
- **Scope**: Includes a skippable intro and a sponsor segment. Excludes a short work that stands alone (`media-work`).
- **Aliases**: chapter, scene, segment, clip
- **Near miss**: An episode of a series: a work of its own.

### continue list (`continue-list`)

- **Definition**: Continue list is a surface value for works the person started and has not finished, for picking up where they stopped.
- **Scope**: Includes continue watching and a resume prompt on a book.
- **Aliases**: continue watching, resume list
- **Near miss**: Up next: new works, not unfinished ones.

### related list (`related-list`)

- **Definition**: Related list is a surface value for the works offered on a work's detail page, as like it.
- **Scope**: Includes more like this and other versions left out.
- **Aliases**: related, more like this, video detail
- **Near miss**: Up next: what plays after.

### search (`search-results`)

- **Definition**: Search is a surface value for works matched to what the person typed, exact matches first.
- **Scope**: Includes a lexical match and a semantic one under a relevance floor.
- **Aliases**: search, query results
- **Near miss**: Home page: no query.

### version of a work (`work-version`)

- **Definition**: Version of a work is a grain value for one realisation of a media work: an edition, a recording, a translation, an abridgement or a cut.
- **Scope**: Includes an audiobook recording by one narrator and a director's cut. Excludes the work itself (`media-work`).
- **Aliases**: edition, recording, translation, abridgement, cut
- **Near miss**: A software or model version, which `recommending` writes as a version of a model or policy.

### creator (`creator`)

- **Definition**: Creator is a grain value for a person or body that makes works: a channel, an author, a narrator, a publisher or a studio.
- **Scope**: Includes a followed channel, an author's other books and a narrator across many recordings. Excludes what they made (`media-work`).
- **Aliases**: channel, author, narrator, publisher, studio
- **Near miss**: A follow of a creator: the act, not the creator (`follow`).

### work collection (`work-collection`)

- **Definition**: Work collection is a grain value for a set of media works kept together: a series, a season, a playlist, a theme or a group.
- **Scope**: Includes a show's season, an author's series and a theme page's members. Excludes a set of items on a screen (`row`).
- **Aliases**: series, season, playlist, theme, group
- **Near miss**: A row: works laid out on a screen, not kept together by the catalogue.

### home page (`home-page`)

- **Definition**: Home page is a surface value for the first screen, offering many eligible works from many providers.
- **Scope**: Includes a front page of rows and a grid of the newest.
- **Aliases**: front page, home, browse
- **Near miss**: Up next: offered beside what is playing.

### every surface (`every-surface`)

- **Definition**: Every surface is a surface value for something that applies on every screen alike, not to one.
- **Scope**: Used for a rule about all of them: relevance floors, exposure logging, children's safeguards.
- **Aliases**: any surface, all surfaces
- **Near miss**: A rule for one surface only.

### media work (`media-work`)

- **Definition**: Media work is a grain value for one film, book or video as a made thing, whichever version of it is shown.
- **Scope**: Includes an episode of a series taken alone, a documentary and a novel. Excludes one edition or recording of it (`work-version`) and a set of works (`work-collection`).
- **Aliases**: work, film, book, episode
- **Near miss**: An edition of a book: the same work, a different version.

## Items

```csv
id,item,from
m01,"A video YouTube no longer has is hidden, not deleted: each sync of every channel rechecks a rolling slice of the library, and a fetch yt-dlp says is unavailable marks it at once; a recheck or fetch that finds it again brings it back.",tubes/docs/overview.md
m02,"Reviews of a work describe the book, not the listener.",recommending-research/rec-item-representation.md
m03,A channel request first filters to X; a search request for an exact title keeps the exact match first.,recommending-research/design/inputs/framework-v0.1.md
m04,"Elearning content offered later (videos, books) is represented as media.",recommending-research/rec-item-representation.md
m05,An unfinished 24-hour book may remain pending for weeks; model resumption hazard and compare with that user's normal listening gaps.,recommending-research/design/inputs/framework-v0.1.md
m06,"Reuse outputs from automated video ingest and scene segmentation where available, with provenance and compatible timestamps.",recommending-research/design/inputs/framework-v0.1.md
m07,"Entities and outside links: author, narrator, series, channel and work/edition identity resolved with match confidence (framework §10.3).",recommending-research/rec-item-representation.md
m08,"Ranking emphasis: Resume intent, recent progress, abandonment uncertainty.",recommending-research/design/inputs/framework-v0.1.md
m09,"Discount autoplay chains with Hu's momentum curve as a prior, and fit it to our own follow-up choices.",recommending-research/rec-implicit-signals.md
m10,Only videos the watching side shows (library.shown) are offered.,tubes/src/tubes/viewing.py
m11,"Catalogue identity: distinguish work, edition, translation, abridgement, recording, narrator, publisher and language.",recommending-research/design/inputs/framework-v0.1.md
m12,Brute-force cosine over each child-safe or channel subset.,recommending-research/rec-item-representation.md
m13,"Use rating shrinkage, source/review count and uncertainty; distinguish popularity, consensus and polarisation.",recommending-research/design/inputs/framework-v0.1.md
m14,"Canonicalise using ISBN/ASIN/provider IDs where licensed, plus normalised title/author/edition matching and explicit match confidence.",recommending-research/design/inputs/framework-v0.1.md
m15,Embeddings against text search (H1): embed the video catalogue.,recommending-research/rec-item-representation.md
m16,Include a sample of underexposed content to avoid an enrichment feedback loop that only improves already popular items.,recommending-research/design/inputs/framework-v0.1.md
m17,"Extract aspects (pacing, prose, depth, accessibility, characterisation, narrative structure, humour, narrator delivery), aspect sentiment, disagreement, review counts and evidence spans.",recommending-research/design/inputs/framework-v0.1.md
m18,"Playback segments can refine topic preferences if available, but segment-level skipping or rewinding must be interpreted cautiously.",recommending-research/design/inputs/framework-v0.1.md
m19,"Example mapping: `video:123` is a 52-minute documentary, topics Roman history/engineering, creator X, editorial D=.8, semantic and presentation vectors.",recommending-research/design/inputs/framework-v0.1.md
m20,Until now Up next was a plain random pick of the library (`library.shuffle`).,tubes/src/tubes/upnext.py
m21,A work-level rating or review cannot establish the quality of a particular narrator.,recommending-research/design/inputs/framework-v0.1.md
m22,"Their example: the most loved film is watched once, a merely liked series every week (papers/hu-2008-implicit-cf).",recommending-research/rec-implicit-signals.md
m23,"A deliberate 30-minute play, followed by a later manual resume, yields two correlated playback episodes and a stronger persistence estimate.",recommending-research/design/inputs/framework-v0.1.md
m24,"Its ranking label is built from watch time, so the comparison partly measures agreement with the authors' own idea of interest.",recommending-research/rec-implicit-signals.md
m25,Removing audiobook-audiobook edges cut coverage from 22.3% to 9.4%.,recommending-research/rec-item-representation.md
m26,A video added on its own brings its channel in unfollowed.,tubes/docs/overview.md
m27,"Ekstrand and Willemsen argue that behaviour measures what people do, not what they would endorse, and cite Netflix's admission that watching ""cannot distinguish between a user deriving value from the service and addiction""; a position paper with no data (papers/ekstrand-2016-behaviorism).",recommending-research/rec-implicit-signals.md
m28,"It probably does not, so external co-consumption may serve audiobooks only, through ISBN or work matching.",recommending-research/rec-item-representation.md
m29,Listen time and content coverage differ at variable playback speed.,recommending-research/design/inputs/framework-v0.1.md
m30,D9: A completed short item is a lower bound on interest and an unfinished audiobook is censored; audiobook completion is a survival model.,recommending-research/design/engine.md
m31,"Many separate voluntary resumptions and a completed long book are strong sustained-preference evidence, but cap within-book correlation and account for habitual listening, sleep timers and offline data.",recommending-research/design/inputs/framework-v0.1.md
m32,Long items get finished less often and short ones more often whatever people think of them; the top slot gets clicked whatever is in it; autoplay keeps going without anyone choosing.,recommending-research/rec-implicit-signals.md
m33,"Log for duration from day one: media duration, unique coverage, wall-clock time, whether the end was reached, what followed, start source.",recommending-research/rec-implicit-signals.md
m34,"Represent users as several interest clusters of item embeddings with recency weights (framework §6.1), and use the mean-embedding kNN as the first baseline for every surface.",recommending-research/rec-item-representation.md
m35,"Up next: Contextually related items, series continuation, optional exploratory bridge.",recommending-research/design/inputs/framework-v0.1.md
m36,Imported co-reading/similar-book vectors can provide neighbours absent in local behaviour.,recommending-research/design/inputs/framework-v0.1.md
m37,"Switch to HNSW (M = 16, ef raised until recall@100 against exact search is above 0.95) only when the measured p95 exceeds the homepage budget.",recommending-research/rec-item-representation.md
m38,"A channel added by link, id or @handle is followed; a sync reads its uploads playlist 50 at a time and asks for the details of videos not already held, 50 per call (one quota unit each).",tubes/docs/overview.md
m39,Example: a completed historical biography with many deliberate listening sessions strengthens historical biography/author/narrator preferences.,recommending-research/design/inputs/framework-v0.1.md
m40,"Long-term behaviour: sample completion may reveal narrator preference; acquisition/download is aspiration, not consumption.",recommending-research/design/inputs/framework-v0.1.md
```

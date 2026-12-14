# Rater prompt: recommending taxonomy, stage 3 (media), stage3-round-2

You are classifying 48 items for a taxonomy agreement test. Use only the definitions below; do not look anything up, do not read any files, and do not use other knowledge of the repos they come from.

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

- **grain**: What level of thing does it name? Values: `media-work`, `creator`, `work-collection`, `work-part`, `work-version`
- **surface**: Which screen is it about? Values: `every-surface`, `search-results`, `theme-page`, `home-page`, `related-list`, `up-next`, `creator-page`, `continue-list`

## Definitions of the values

### home page (`home-page`)

- **Definition**: Home page is a surface value for the first screen, offering many eligible works from many providers.
- **Scope**: Includes a front page of rows and a grid of the newest.
- **Aliases**: front page, home, browse
- **Near miss**: Up next: offered beside what is playing.

### continue list (`continue-list`)

- **Definition**: Continue list is a surface value for works the person started and has not finished, for picking up where they stopped.
- **Scope**: Includes continue watching and a resume prompt on a book.
- **Aliases**: continue watching, resume list
- **Near miss**: Up next: new works, not unfinished ones.

### search (`search-results`)

- **Definition**: Search is a surface value for works matched to what the person typed, exact matches first.
- **Scope**: Includes a lexical match and a semantic one under a relevance floor.
- **Aliases**: search, query results
- **Near miss**: Home page: no query.

### media work (`media-work`)

- **Definition**: Media work is a grain value for one film, book or video as a made thing, whichever version of it is shown.
- **Scope**: Includes an episode of a series taken alone, a documentary and a novel. Excludes one edition or recording of it (`work-version`) and a set of works (`work-collection`).
- **Aliases**: work, film, book, episode
- **Near miss**: An edition of a book: the same work, a different version.

### up next (`up-next`)

- **Definition**: Up next is a surface value for the works offered beside or after the one playing.
- **Scope**: Includes series continuation and an exploratory bridge to another work.
- **Aliases**: next up, autoplay queue, what to watch next
- **Near miss**: Related list: offered about the work being looked at, not played.

### theme page (`theme-page`)

- **Definition**: Theme page is a surface value for works that belong to a subject or group, strictly or with a clearly labelled widening.
- **Scope**: Includes a group of videos and a genre shelf.
- **Aliases**: group page, topic page, genre page
- **Near miss**: Creator page: a maker, not a subject.

### related list (`related-list`)

- **Definition**: Related list is a surface value for the works offered on a work's detail page, as like it.
- **Scope**: Includes more like this and other versions left out.
- **Aliases**: related, more like this, video detail
- **Near miss**: Up next: what plays after.

### work collection (`work-collection`)

- **Definition**: Work collection is a grain value for a set of media works kept together: a series, a season, a playlist, a theme or a group.
- **Scope**: Includes a show's season, an author's series and a theme page's members. Excludes a set of items on a screen (`row`).
- **Aliases**: series, season, playlist, theme, group
- **Near miss**: A row: works laid out on a screen, not kept together by the catalogue.

### creator (`creator`)

- **Definition**: Creator is a grain value for a person or body that makes works: a channel, an author, a narrator, a publisher or a studio.
- **Scope**: Includes a followed channel, an author's other books and a narrator across many recordings. Excludes what they made (`media-work`).
- **Aliases**: channel, author, narrator, publisher, studio
- **Near miss**: A follow of a creator: the act, not the creator (`follow`).

### version of a work (`work-version`)

- **Definition**: Version of a work is a grain value for one realisation of a media work: an edition, a recording, a translation, an abridgement or a cut.
- **Scope**: Includes an audiobook recording by one narrator and a director's cut. Excludes the work itself (`media-work`).
- **Aliases**: edition, recording, translation, abridgement, cut
- **Near miss**: A software or model version, which `recommending` writes as a version of a model or policy.

### every surface (`every-surface`)

- **Definition**: Every surface is a surface value for something that applies on every screen alike, not to one.
- **Scope**: Used for a rule about all of them: relevance floors, exposure logging, children's safeguards.
- **Aliases**: any surface, all surfaces
- **Near miss**: A rule for one surface only.

### creator page (`creator-page`)

- **Definition**: Creator page is a surface value for one creator's own works, filtered strictly to them.
- **Scope**: Includes a channel page and an author's page.
- **Aliases**: channel page, author page
- **Near miss**: Theme page: a subject, not a maker.

### part of a work (`work-part`)

- **Definition**: Part of a work is a grain value for a stretch inside one work: a chapter, a scene, a segment or a clip.
- **Scope**: Includes a skippable intro and a sponsor segment. Excludes a short work that stands alone (`media-work`).
- **Aliases**: chapter, scene, segment, clip
- **Near miss**: An episode of a series: a work of its own.

## Items

```csv
id,item,from
f01,A creator's page groups episodic videos by season and multi-book sagas by series instead of flattening every installment into an undifferentiated grid.,written for this round
f02,The up next list beside what is playing automatically skips marked sponsor segments at the end of a video and advances directly to the next queued item.,written for this round
f03,"The home page displays only the household's preferred edition, translation, or recording on a work's card instead of listing every version side by side.",written for this round
f04,The started-but-unfinished list collapses an active season or book series into one continuation entry pointing to the next uncompleted installment.,written for this round
f05,"Across every screen, selecting a channel, author, or narrator name opens that creator's page without interrupting active playback.",written for this round
f06,"The related list on a work's page filters out alternate editions, abridgements, and translations of the current work so those versions stay in the version switcher rather than crowding recommendations.",written for this round
f07,A creator's page indicates when a channel's videos routinely contain marked sponsor segments and exposes a per-channel toggle to skip those segments automatically.,written for this round
f08,"Every screen treats a film, book, or video as a unified library item with one stable detail page, one completion flag, and one household rating.",written for this round
f09,A theme's page can link directly to a specific scene or chapter inside a longer film or anthology audiobook so thematic curation is not limited to whole works.,written for this round
f10,A creator's page presents one canonical biography and alias list that merges duplicate name spellings imported from video feeds and audiobook metadata.,written for this round
f11,"A creator's page separates roles such as author, narrator, and channel host into distinct tabs when the same person contributes to the library in more than one capacity.",written for this round
f12,"The home page keeps individual chapters, scenes, and sponsor segments out of top-level shelves, offering a chapter jump preview only after the user opens a title.",written for this round
f13,A theme's page offers a language toggle that switches displayed titles to available translations or dubbed editions without duplicating entries.,written for this round
f14,Search indexes chapter titles and bookmarked scene notes so clicking a part-level match opens playback directly at that timestamp inside the video or audiobook.,written for this round
f15,"Search provides filters for unabridged recordings, director's cut editions, and specific translations whenever multiple versions of a work exist in the library.",written for this round
f16,Every screen excludes marked sponsor segments from displayed runtimes and progress percentages so duration readouts reflect only actual program content.,written for this round
f17,"The home page promotes a series, season, or household playlist into the top row whenever a new installment joins that collection within the past month.",written for this round
f18,"Every screen renders a creator's primary name alongside a role label whenever a narrator and an author share credit, avoiding ambiguity about who wrote or performed the material.",written for this round
f19,"Search places matching series, seasons, playlists, and themes in a distinct collections section above individual titles when the query names a collection.",written for this round
f20,"The list of started and unfinished items removes a book, film, or video automatically once playback passes ninety-five percent of its duration.",written for this round
f21,"The up next list beside the active player excludes any film, book, or video that the current profile already marked as watched or finished.",written for this round
f22,"Search resolves narrator pen names, former channel handles, and co-author spellings to the same canonical creator record.",written for this round
f23,"Search ranks an exact title match for a film, book, or video above partial description matches regardless of whether the work is an audiobook or a video.",written for this round
f24,"On a work's page, the related list lets the user mute a specific narrator or channel directly from a card so that creator's catalog stops appearing in recommendations.",written for this round
f25,"The unfinished items list lets a household member filter by a single author, narrator, or channel to resume one creator's backlog without scrolling past others.",written for this round
f26,"On the in-progress list of started works, each entry remembers which exact recording, edition, or abridgement was left unfinished and resumes that version by default.",written for this round
f27,"While an audiobook plays, the up next list beside the player lets the listener toggle between upcoming chapters of the current recording and subsequent titles in the queue.",written for this round
f28,The related list on a work's page pairs audiobooks and videos about the same historical event or subject so a book can lead directly to a companion film.,written for this round
f29,"On every screen, reordering works inside a household playlist updates that playlist's order immediately without altering the canonical numbering of any underlying series or season.",written for this round
f30,The up next list beside the player deprioritizes consecutive entries from the same channel or narrator once the user skips two items by that creator in one session.,written for this round
f31,The related list on a work's page can anchor its recommendations to the currently selected chapter or bookmarked scene when a long compilation video covers multiple unrelated topics.,written for this round
f32,The up next list beside what is playing carries forward the active language and unabridged preference when queueing the next book's recording or film's translation.,written for this round
f33,"A theme's page includes a contributors strip ranking the channels, authors, and narrators who appear most frequently within that theme.",written for this round
f34,A theme's page organizes its holdings into curated sub-playlists and multi-part series so visitors can browse by structure rather than only by flat alphabetical order.,written for this round
f35,"On the list of started and unfinished items, each row displays the title of the current chapter or last active scene beside the remaining-time bar so users recall where they stopped.",written for this round
f36,"The home page limits any single channel, author, or narrator to at most two featured cards so one prolific creator never crowds out the rest of the library.",written for this round
f37,"Every screen displays a compact version badge whenever a work card represents an abridged recording, a translated edition, or a restored cut.",written for this round
f38,"Across every screen, playback progress markers remain anchored to the specific recording, translation, or edition being played rather than assuming identical timestamps across versions.",written for this round
f39,"The home page collapses a film, book, or video into a single representative tile rather than repeating the same title across multiple shelves.",written for this round
f40,"A creator's page lets the household pin one flagship film, book, or video at the top of the catalog ahead of chronological releases.",written for this round
f41,The related list on a work's page displays sibling entries from the same series or season in a labeled strip ahead of unrelated playlists.,written for this round
f42,"When playback begins from inside a season, series, or playlist, the up next list beside the player locks its remaining slots to that collection's sequence before reverting to general picks.",written for this round
f43,"Every screen renders a collection card with a stacked-cover treatment and an item count so series, seasons, and playlists are visually distinct from single works.",written for this round
f44,"When a search query matches text unique to an edition's subtitle or a translator's note, search highlights that specific version directly inside the result row.",written for this round
f45,"On every screen, hovering over or focusing on a work's card reveals its original release year, media format, and total duration.",written for this round
f46,"A creator's page identifies the exact recording, edition, or translation a narrator or translator worked on instead of crediting them across every version of the title.",written for this round
f47,A theme's page allows pinning an introductory video or book as the recommended starting work for newcomers to that topic.,written for this round
f48,The home page stamps each newly added film or video with its full runtime so household members can pick a work that fits the time they have available.,written for this round
```

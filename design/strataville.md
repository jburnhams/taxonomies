# Strataville • From a taxonomy to a playable town

> **Amended 2026-12-29** by Jonathan's decision on who keeps what. The words are being agreed in [`domains/world/`](../domains/world/scope.md). A town's logical layout and exact dimensions are data in strata-taxonomy, marked as fictional. strata-game builds the OpenUSD world from them, asks strata-taxonomy questions such as driving directions, and keeps what changes in play.

**Design proposal for discussion.** A designer should be able to add a road and a shop in a few lines, check who can reach the shop, then build the town offline. A player selecting the shop door should be able to discover which business it serves and which street it opens onto. Both operations use the same identities.

## 1. Start with meanings

A shop can change its name, move to another building or close. The building can survive all three events. Give the business, premises and building separate identities as soon as the game needs to distinguish them.

| Question | Where the answer belongs | Example |
|---|---|---|
| Which sense of the word? | Shared vocabulary | “Shop” as a place, distinct from the verb |
| What kinds of things can be related, and how? | Domain ontology | A business occupies premises. A door provides access to a space. |
| What is true here? | World graph | Westhaven Bakery occupies unit 7. |
| What is typical? | Reusable defaults | A drawer is usually openable. |
| Where is this one? | Physical layout | Unit 7 faces High Street. Its door is 12 m from the corner. |
| What changed during play? | Saved state | The door is locked and the delivery van is waiting. |

### Reuse the existing tables

Follow the [places design](places.md) distinction between kinds and individual places. Keep the vocabulary in this repository, and both the reusable knowledge and the town instances in strata-taxonomy's database, with each world's facts apart from facts about the real one.

- [Meaning links](../data/meanings/links.csv) distinguish the noun shop (`oewn-04209460-n`) from the verb (`oewn-02330964-v`). Preserve each mapping's scope and review status. A broader match cannot justify treating two concepts as identical.
- [Meanings](../data/meanings/meanings.csv) links the eating fork (`oewn-03388794-n`) to Wikidata [Q81881](https://www.wikidata.org/wiki/Q81881). Every fork in town can share that meaning. Each individually tracked fork gets its own world ID.
- [Physical defaults](../data/world/physical.csv) gives a drawer a typical height of 0.2 m, a mass of 3 kg and the affordances `container` and `openable`. A particular cabinet can override those values. The 10 m entry for a motorway must never determine the length of a route.
- [Parts](../data/world/parts.csv) describes four spinning wheels for a typical automobile. A wheel is a component. A fork in a drawer is movable contents. Taking out the fork changes containment without changing the drawer's design.

The physical tables currently use labels. Add a reviewed link from each concept and variant to a stable meaning or local concept ID before joining across domains. Keep ambiguous rows unresolved. In particular, “fork and knife” describes a different object from a single fork.

### Give each domain a small, explicit vocabulary

Use [SKOS](https://www.w3.org/TR/skos-reference/) for labels, broader concepts and mappings between schemes. Use typed relations for facts such as occupancy, access and movement. A broader term alone does not establish a simulation rule. Record a definition, allowed subjects and objects, direction, units where relevant, and one counterexample for each important relation.

[JSON-LD](https://www.w3.org/TR/json-ld11/) can publish those facts as a linked graph. Keep a versioned context with the project so short names expand consistently offline. Reuse a published term when its definition fits. Keep game-specific rules local. A Wikidata ID for a bakery supplies a reference concept. Opening hours, delivery requirements and building choices still need authored facts or explicit defaults.

## 2. Author the logical town

Start with the questions a traffic simulation must answer. Can a van leave the motorway, enter High Street and deliver to the bakery? Can it return the same way? Would a bridge over High Street create another route?

The following is proposed authoring shorthand. A reader expands it into entities and typed links. The designer need not write RDF or supply coordinates for every object.

```yaml
town: westhaven
local_types:
  bakery: {kind: business, definition: "A business that makes and sells baked goods."}
junctions: [exit_4, market, station]
roads:
  - {id: ramp, from: exit_4, to: market, direction: one_way}
  - {id: high_st, from: market, to: station, direction: both}
shops:
  - {id: bakery, type: bakery, frontage: high_st, access: [walk, van]}
```

Here `bakery` is a local ID in Westhaven. Its type resolves in the local vocabulary under `local_types`, separately from the instance ID. The shop entry requests premises and access. The build assigns a unit, a customer entrance and a legal delivery stop, reusing existing ones where possible. The business can later move without changing its ID.

**Roads connect through named junctions.** Expand each two-way segment into two directed edges. In this example allow compatible movements at shared endpoints by default, excluding U-turns. Record each restriction as an ordered sequence of directed edges with a rule (prohibited or only permitted), travel mode and applicable times. A simple turn spans two edges.

For an OSM restriction through a way, expand the approach, all intervening segments and the departure in travel order. Preserve the source relation ID and flag ambiguous mappings before publishing. The router tracks matching sequence prefixes alongside its current junction so arrivals with different histories remain distinct. For example, a ban on `A → B → C` still allows `D → B → C` even though both trips share the final turn.

Split a long named street into segments at junctions while retaining the street ID. Crossing lines on a map create no connection by themselves.

A van can travel from exit 4 through Market onto High Street. It cannot return up the one-way ramp. Adding a van turn restriction from the ramp onto High Street removes the outbound route too. None of these tests requires a mesh.

Frontage alone does not prove access. After placement, connect the door to the pedestrian network and the delivery stop to the correct carriageway and side of the street. Validate the walk from the stop to the door. Estimate travel costs before placement, then recompute them from measured lengths, speeds and junction delays. Compile the resulting graph into routing tables usable with all visual layers unloaded.

## 3. Decide what is fixed before generating anything

Fix individual properties independently. The same building can have a surveyed outline, a hand-modelled facade and a generated kitchen.

| Scope | Preserve | Generate offline |
|---|---|---|
| Historic centre | Imported street alignments, junction IDs and restrictions | Pavements, markings and street furniture |
| Authored station | USD asset, platform elevations, door and road connection points | Paths and approach roads meeting those points |
| New neighbourhood | Required destinations, road connections and land budget | Alignments, blocks, plots, buildings and interiors |
| Kitchen | Cabinet dimensions and drawer travel | Utensils that fit the drawer |

For imported OSM data, retain source IDs, ordered way nodes and restriction relations. For an authored game location supplied as geometry alone, annotate entry points, permitted modes and connections once. A mesh cannot tell us whether a gate admits delivery vans.

Use the frame our code already has (right-handed, Y up, +Z to the front, in metres) and record its geographic transform for real places. Convert imported axis and unit conventions at the boundary. Give fixed areas explicit connection points with position, heading, elevation and allowed connections. If an approach road cannot meet a fixed bridge at a legal gradient, report the conflicting constraints and leave the bridge untouched.

## 4. Link the layout to OpenUSD at every scale

Use OpenUSD for the composed physical layout. Keep a stable world ID on each independently meaningful placement. A road can span tiles, a building can house several shops, and a reusable fork model can appear thousands of times. Keep asset identity, world identity and current USD path separate.

| Selected in the scene | Follow the ID to | What the game can answer |
|---|---|---|
| Motorway deck | Segment and parent route | Which exits are reachable? |
| Lane marking | Lane and permitted movements | Can a van turn here? |
| Shop door | Entrance, unit and current occupant | Which business does it serve? |
| Drawer | Cabinet component and containment records | What can I take out? |
| Fork | Individual item and shared meaning | Who owns it and where is it now? |

A minimal proposed binding uses an ordinary OpenUSD custom attribute. The namespace is a local convention. No compiled schema plugin is required.

```usda
#usda 1.0
(
    metersPerUnit = 1
    upAxis = "Y"
)

def Xform "Westhaven"
{
    def Xform "HighStreet"
    {
        custom string strata:entityId = "urn:strataville:westhaven:high_st"
    }
}
```

The offline build writes a reverse index from each ID to its USD paths and roles, such as centreline, carriageway, collider or distant proxy. Selecting an untagged asphalt mesh walks up to the nearest tagged placement. For a batched mesh or point instancer, resolve the selected face subset or stable instance ID through the index. Keep per-copy identities outside shared prototypes. Rebuild the index whenever composition changes.

A centreline can appear as a USD guide curve for inspection. Its associated segment ID leads to the alignment data, lane definitions and legal movements. Traffic code reads those records directly. The supplied NVIDIA street layer illustrates why this matters. Its 2,413 assemblies carried transforms and references, with no authored junction relationships.

## 5. Build offline and save changes separately

1. **Resolve meanings.** Pin the vocabulary snapshot, mappings, rules, assets and world seed. Flag ambiguous types and missing references.
2. **Validate the graph.** Check endpoints, movements and required destinations. Distinguish an intentional one-way route from an inaccessible shop.
3. **Place the town.** Load fixed constraints first. Fit alignments, blocks, plots and entrances. Record generated entities and explicit connections back to their sources.
4. **Generate detail.** Produce lane geometry, buildings, interiors and objects. Derive random choices from stable IDs and the relevant rule version so adding a shop cannot reshuffle unrelated drawers.
5. **Publish together.** Write the resolved graph, routing data, USD layers, reverse index and build manifest as one version. Check that every link resolves before replacing the previous build.

Keep fixed sources, generated layers and deliberate overrides separate. A designer can promote a generated frontage to a fixed asset while retaining its ID. Record dependencies so a changed shop sign rebuilds its appearance, while a changed road alignment also rechecks affected plots, entrances and routes. The existing [Strata workflow library](https://github.com/jburnhams/strata-python) is a candidate for caching these versioned steps.

The game streams prebuilt assets. Opening a drawer reveals its prepared contents. Moving a fork records its new container and pose in the save. Reopening the old drawer must not spawn a duplicate. If a later build removes a saved entity, require an explicit migration or flag the unresolved ID before loading that save.

## 6. First proof in Westhaven

Build one fixed station and one generated street with a bakery, a kitchen and a drawer. Use the same small world for five acceptance tests.

| Change | Expected result |
|---|---|
| Test the ramp with USD unloaded, then ban the van turn at Market | Before the ban a van can travel from exit 4 to Station but cannot return to exit 4. After the ban the outbound trip also fails. |
| Import a ban on the directed edges A → B → C in a separate network | Reject A → B → C and allow D → B → C for the same vehicle and time. |
| Add a second shop | The build finds accessible premises or reports why it cannot. The station and existing drawer stay unchanged. |
| Select the shop door, then rename its USD prim and rebuild | Both selections resolve to the same entrance and occupant. |
| Take the fork, save and reload the district | The fork exists once, in its new location, with the same meaning and identity. |

The first design decision to test is whether the short shop declaration gives the generator enough information to choose acceptable access. If designers repeatedly correct the same choice, expose that constraint in the authoring vocabulary.

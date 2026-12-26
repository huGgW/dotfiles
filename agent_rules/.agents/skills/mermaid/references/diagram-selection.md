# Diagram selection

How to pick the Mermaid diagram type that best fits a request, with the
evidence behind each rule. `SKILL.md` carries the short version; read this file
when two types still seem to fit, when the best type cannot render on the
target, or when you need to justify the choice.

Evidence tags:

- `[source]`: a published criterion from a primary or high-trust source
  (listed under [Sources](#sources)).
- `[syntax]`: follows directly from what the Mermaid syntax can or cannot
  express (see the per-type reference).
- `[judgment]`: this skill's own rule where no source was found. Treat it as a
  default, not a fact, and override it when the request says otherwise.

## Contents

- [Procedure](#procedure)
- [Confusable pairs](#confusable-pairs)
- [Fallbacks when the best type cannot render](#fallbacks-when-the-best-type-cannot-render)
- [When Mermaid cannot carry it](#when-mermaid-cannot-carry-it)
- [Sources](#sources)
- [Known gaps](#known-gaps)

## Procedure

1. **Name the message first, then the type.** Decide what the reader should
   take away (a sequence, a change of state, a structure, a quantity, a
   hierarchy, a cause) before choosing a diagram. `[source]` FT Visual
   Vocabulary and the EU Data Visualisation Guide both start chart choice from
   the message: "Once you have identified the pattern best fitting the message
   of your story, the Vocabulary gives you some suggestions."
2. **Map the message to a family:**

   | Message | Look at first |
   |---|---|
   | Steps and decisions in a process | flowchart |
   | Who sends what to whom, in order | sequence (ZenUML only if asked) |
   | How one thing changes state in response to events | state |
   | Structure of code or a domain | class |
   | Structure of stored data | ER |
   | System boundaries, containers, deployment | C4; block for fixed placement |
   | Requirements and their trace links | requirement |
   | Event-sourced or event-driven system over time | event modeling |
   | AI agents, tools, and the flow between them | agentflow |
   | Branches and merges | gitGraph |
   | Work scheduled with durations and dependencies | gantt |
   | Events or eras in order, no durations | timeline |
   | One actor's experience across steps, with sentiment | user journey |
   | Work items by status | kanban |
   | Free hierarchy of ideas around one topic | mindmap |
   | Causes of one effect, grouped by category | ishikawa |
   | Share of a whole | pie (few parts) or treemap (nested) |
   | Values across categories or over time | XY chart (bar, line) |
   | Quantities flowing between stages | sankey |
   | Items classified on two axes | quadrant chart |
   | Bit or byte layout | packet |

3. **Prefer the specific type over flowchart.** A flowchart can imitate most
   diagrams, which is why it is the default failure: without guidance, models
   redraw fishbones, journeys, and state machines as flowcharts and lose the
   semantics the specific type carries (scores, states, cause categories,
   durations). Use flowchart when the message really is steps and decisions,
   or as a fallback. `[judgment]`, observed in this skill's evals.
4. **Check the target renderer** before committing to a recent type (see the
   version table in `SKILL.md`), and use a fallback below when needed.
5. **State the choice.** Tell the user which type you used and why in one line,
   so they can redirect if their intent was different.

## Confusable pairs

| Pair | Choose the first when | Choose the second when | Evidence |
|---|---|---|---|
| flowchart vs state | the boxes are steps or actions in a procedure | the boxes are conditions one object is in, and arrows are events that move it | `[source]` Fowler: state diagrams "are good at describing the behavior of an object across several use cases"; Ambler: draw them "when a class exhibits different behavior depending on its state" |
| flowchart vs sequence | the point is control flow: branches, loops, decisions | the point is which participant calls which, in what order, within one scenario | `[source]` Fowler: use sequence diagrams "to look at the behavior of several objects within a single use case"; they "are not so good at precise definition of the behavior" |
| sequence vs ZenUML | default | the user asks for ZenUML or code-style nesting, and the host loads the ZenUML plugin | `[judgment]`; `[syntax]` ZenUML is an external plugin |
| class vs ER | the model is a domain or code design: behavior, inheritance, methods | the model is a database schema: tables, keys, cardinality | `[source]` Ambler: class diagrams serve "conceptual/domain modeling and detailed design modeling"; a physical data model is for "the internal schema of a database" |
| C4 vs block vs flowchart | C4: architecture at a named zoom level (people and systems, containers and technologies, components, deployment) | block: the author must control placement in columns; flowchart: a quick boxes-and-arrows sketch without C4 semantics | `[source]` c4model.com on what each C4 level shows; the C4-vs-block-vs-flowchart choice itself is `[judgment]` |
| C4 levels | context: people and software systems, no technology detail | container: technology choices and how containers communicate; deployment: one diagram per environment; component: only when it adds value | `[source]` c4model.com |
| event modeling vs sequence/flowchart | the system is described as commands, events, and views along one timeline with no branching | sequence: message order between participants; flowchart: branching logic | `[source]` eventmodeling.org: "on a time line and with no branching" |
| agentflow vs flowchart | the reader needs who acts (agent), with which tool, and what contract holds per step | plain steps and decisions | `[source]` Mermaid agentflow docs (official for its own scope) |
| requirement diagram vs table | the point is relationships between a few requirements (derive, satisfy, verify) | many requirements need listing; use a Markdown table or matrix instead of Mermaid | `[source]` IREB RE Magazine: the diagram "has a distinct disadvantage when viewing large numbers of requirements" |
| gantt vs timeline | tasks have dates or durations, and dependencies matter | events or periods are ordered, but durations and dependencies do not matter | `[syntax]` timeline has no duration or dependency syntax; no independent source separates the two |
| user journey vs flowchart/timeline | the story is one actor's experience across steps, with sentiment per step | flowchart: system logic; timeline: events without an actor's point of view | `[source]` NN/g: "Journey maps should always include a point of view — an actor." |
| kanban vs table | the point is work items moving through status columns | items need several attributes compared side by side | `[source]` Atlassian (vendor) on kanban's purpose; table side is `[judgment]` |
| mindmap vs ishikawa | ideas branch freely from one topic | the root is one effect or problem and branches are cause categories | `[source]` ASQ on fishbone: identify causes of an effect by "sorting ideas into useful categories" |
| pie vs bar vs treemap | pie: the share of a whole is the message and parts are few | bar (XY chart): sizes must be compared, especially small differences; treemap: the whole is nested in levels | `[source]` FT: if interest is "solely in the size of the components, consider a magnitude-type chart"; Datawrapper: a 3% difference is "practically invisible in a pie"; FT: treemap for "hierarchical part-to-whole relationships" |
| bar vs line | categories without a natural order, or a few points in time | a continuous axis, usually time with many points | `[source]` FT, Atlassian: line charts "show changes in value across continuous measurements" |
| sankey vs flowchart/treemap | quantities flow from stage to stage in one direction | flowchart: structure or order without quantities; treemap: proportions without flow | `[source]` EU Data Visualisation Guide on sankey flows; loops back upstream break a sankey; flowchart side is `[judgment]` |
| quadrant vs XY chart | items are classified into four labelled groups by two criteria (impact/effort, urgency/importance) | the relationship between two continuous variables matters | `[source]` FT for the scatter side; quadrant side is `[judgment]` (vendor practice only) |
| chart vs table | a pattern, trend, or proportion is the message | exact values are the message | `[source]` Atlassian: "When exact values are of interest … include them in an accompanying table" |

## Fallbacks when the best type cannot render

Use these when the target renderer is older than the version the best type
needs (see the version table in `SKILL.md`) or when a plugin is missing. Tell
the user what the fallback loses. `[judgment]`, with `[syntax]` support from
the per-type references.

| Best type | Fallback | What is lost |
|---|---|---|
| ishikawa | flowchart LR with one subgraph per cause category pointing at the effect; or mindmap | fishbone shape |
| event modeling | flowchart LR with subgraphs per lane (UI, commands, events, views) | timeline semantics, slices |
| agentflow | flowchart with shapes for agents, tools, and decisions | agent and contract semantics |
| block | flowchart with subgraphs | exact column placement |
| grid layout | default layout | deterministic placement |
| xychart, sankey, treemap, quadrant | Markdown table, or a pre-rendered SVG committed next to the `.mmd` source | interactivity in the host; nothing if the SVG is used |
| packet | Markdown table of bit ranges | bit-ruler layout |
| kanban | Markdown table with a status column | board layout |
| ZenUML | sequence diagram | code-style nesting |

## When Mermaid cannot carry it

Whether a visual is needed at all is decided outside this skill
(`visual-first-explanation`). Once a Mermaid diagram is on the table, switch
away from it only for Mermaid-specific limits:

- **Too large to read:** split by boundary or zoom level (for example C4
  context, then one container diagram per system) instead of one diagram with
  dozens of nodes.
- **No Mermaid type expresses it:** geographic maps, free-form layouts,
  precise UI mockups. Say so and suggest a different tool.
- **The target cannot render any acceptable type:** use the fallbacks above or
  a pre-rendered image.

## Sources

High trust (creator, author, or standards body):

- Martin Fowler, *UML Distilled*, chapters 4 (sequence), 10 (state), 11
  (activity). Book; the sequence quote was read via a secondary quotation.
- Scott Ambler, Agile Modeling artifacts:
  `https://agilemodeling.com/artifacts/stateMachineDiagram.htm`,
  `classDiagram.htm`, `physicalDataModel.htm`, `activityDiagram.htm`.
- Simon Brown, C4 model: `https://c4model.com` (system context, container,
  component, and deployment diagram pages).
- Adam Dymitruk, Event Modeling:
  `https://eventmodeling.org/posts/what-is-event-modeling/`.
- Financial Times, Visual Vocabulary:
  `https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary`.
- EU Data Visualisation Guide:
  `https://data.europa.eu/apps/data-visualisation-guide/choosing-charts-the-message`
  and `.../sankey-and-alluvial-diagrams`.
- Nielsen Norman Group, "Journey Mapping: 9 FAQs" and "Journey-Mapping
  Approaches" (nngroup.com).
- ASQ, "What is a Fishbone Diagram?": `https://asq.org/quality-resources/fishbone`.

Medium trust (practitioner body or vendor education):

- IREB RE Magazine, "Modeling Requirements with SysML".
- Datawrapper, "A friendly guide to choosing a chart type":
  `https://www.datawrapper.de/blog/chart-types-guide`.
- Atlassian, "Essential chart types for data visualization" and "What is a
  kanban board?".

Read only through secondary summaries, so not quoted: Stephen Few on pie
charts and tables; Kosara and Skau (Tableau Research) on pie-chart accuracy.

## Known gaps

No independent source was found for these choices; the rules above are
`[judgment]` and should yield to the user's stated preference:

- C4 versus block versus flowchart for architecture sketches.
- ZenUML versus sequence.
- Gantt versus Mermaid timeline (FT's "timeline" is closer to a gantt).
- Quadrant chart versus scatter, kanban versus table.
- A maximum number of pie slices: sources disagree and give no number.

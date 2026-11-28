# Collecting Useful Building Data

## Decide what the model should learn

The dataset depends on the generation approach. A blueprint planner needs prompt-to-blueprint examples. A retrieval system needs searchable structure metadata and clear licenses. A voxel model needs normalized 3D structures, and ideally descriptions or labels that condition generation. Do not collect structures before choosing a representation and evaluation goal.

## Potential sources

- **Original structures created for the project:** best control over quality, metadata, and licensing; expensive in creator time and likely limited in variety.
- **Community schematics and maps:** can provide variety, but each source has its own license, attribution rules, quality, and format. Obtain permission where required and preserve provenance.
- **Procedurally generated examples:** inexpensive to scale and useful for learning dimensions, rooms, and structural rules, but can teach repetitive styles and artificial distributions.
- **Public research datasets and code releases:** potentially useful starting points, but check the dataset license, scope, version assumptions, and intended use. Reproduce their preprocessing before mixing data.
- **Human-authored prompt/plan pairs:** useful for style and constraint interpretation. Keep the author, prompt, edits, and rights metadata with each example.

Do not assume that publicly downloadable content is free to redistribute or use for training. Track source URL or identifier, creator when known, license, attribution text, retrieval date, and any use restrictions. Exclude data whose rights are unclear for the intended use.

## Normalize structures consistently

Create a canonical internal representation that records:

- Minecraft edition and data/version assumptions;
- dimensions, origin, orientation, and bounding box;
- palette and block counts;
- block identifiers and complete relevant block states;
- block entities or entities only if the project will support them;
- air/empty semantics, including whether air means “leave unchanged” or “clear this cell”;
- source format, conversion tool, and conversion warnings.

Keep original files immutable and store normalized outputs separately. Write converters with round-trip tests for the formats the project supports. Unknown blocks should be reported and handled by an explicit policy, not silently mapped to arbitrary materials.

## Build useful labels

For each structure, capture factual metadata where possible: category, approximate style, dimensions, floors, palette, rooms, roof type, and notable features. Distinguish machine-extracted facts from human judgments. If creating prompt/blueprint pairs, ask creators to write descriptions independently of the generated blueprint when feasible; descriptions copied mechanically from the blueprint can make evaluation unrealistically easy.

For fictional or named-architecture prompts, record whether the example is an interpretation, a reference-based reconstruction, or an original design. Do not label an approximate interpretation as an exact replica.

## Quality control and deduplication

- Reject empty, corrupted, implausibly huge, or clearly incomplete files.
- Detect exact duplicates by content hash and near-duplicates by structural fingerprints.
- Inspect a sample of structures visually in a renderer or test world.
- Check for floating fragments, excessive filler, invalid blocks, and unusable interiors.
- Normalize coordinate transforms and rotations so duplicated orientations do not inflate counts.
- Preserve a record of filtering decisions so the dataset can be rebuilt.

## Split data to avoid leakage

Split by source, creator, or structure family where possible, not only by randomly assigning individual files. Near-identical versions of one build should remain in the same split. Keep test examples untouched during prompt design and training. Publish the split method and dataset version with evaluation results.

## Feedback from use

User edits and ratings can improve the system, but they should be collected deliberately. Ask for consent where appropriate, minimize personal/world data, and explain retention and use. Store the original generated plan separately from user modifications so they can be distinguished. A corrected structure is not automatically a clean training target: record what was changed and why, or the model may learn arbitrary edits without the prompt context.

## A practical starter dataset

For an MVP, create a small, carefully curated set of original structures spanning a few categories and difficulty levels. Pair each with dimensions, palette, component labels, and one or more natural-language briefs. Use the set first as a benchmark and template library, not immediately as training data. Expand it only when evaluation shows which categories or constraints are underrepresented.

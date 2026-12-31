# Shere template specification · draft 1

Only GitHub PRs in shere-templates can introduce designs. The platform publishes the canonical JSON Schema and validator. Pin a reviewed release by digest. Until that validator exists, bootstrap CI blocks template payloads.

Use templates/{category}/{slug}/ with lowercase hyphenated slugs. One design per PR. Include template.json, fields.json, sample-data.json, preview.webp, README.md, LICENSE, assets.json and assets/. Include index.html for web, image.html for image and print.html for PDF, shared styles.css and optional animations.css.

Manifest requires globally unique id, name, category, semver, schemaVersion, ordered creators with GitHub numeric ID and login, locales, formats, layout mapping, license and component list. Declare image width and height in pixels, print page size and margins, web breakpoints. At least one format. Reject unknown keys, duplicate IDs, traversal, symlinks and missing references. Provide original or explicitly cleared fonts, illustrations and fictional demo assets. Record source, author, digest, license, embedding and clean export permissions for each.

Fields declare stable key, type, localised label, required flag, constraints and sample. Support text, textarea, local date, time with zone, image ID, validated HTTPS link, bounded number, enumerated select and bounded repeating group. No executable expressions. Map text slots through data-field and registered components through data-component. Samples must validate. Validate grapheme length and measured fit. Never silently truncate.

Example acceptance fixture — a Holi image with name (required, 40 graphemes) and message (optional, 120), 1080 × 1920. Test a Gujarati name, empty optional value, overflow and invalid image reference. Wedding fixture adds multiple events, photograph, gallery, map and countdown with a static print fallback.

## Publication contract

A fork PR uses isolated hosted runners, read-only permissions and no secrets. Validate metadata, contributor identity, allowed files, licences, parser rules, asset limits, layouts and screenshots. A human reviews visual quality, rights and co-author consent. On protected main merge, rebuild from exact commit with trusted tooling. Never execute package scripts from designs or reuse PR artifacts. Generate deterministic bundles, previews, checksums and provenance. A restricted release job publishes versioned artifacts after verification. Platform polls releases, verifies source, digest and schema, imports transactionally and swaps active catalogue pointer. No platform deploy per design. Replays are idempotent. Failure leaves previous catalogue intact. Rollback selects previous release. Preserve pinned site versions unless quarantined for safety or rights.

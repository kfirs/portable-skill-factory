---
name: okf-capabilities
description: >-
  Find, read, create, and maintain Open Knowledge Format (OKF) capability cards
  for any project. Use when investigating feature behavior, APIs, data stores,
  permissions, or invariants, when implementing changes that affect a project's
  capability cards, or when recording a durable project decision.
---

# OKF capability cards

A capability card describes one project behavior or boundary and points to the
source files that establish it. Keep it short enough to scan in one pass.

## Find the bundle

Use the repository, revision, or bundle the user identifies. Otherwise, use the
active checkout for the task. If several checkouts could match and the target
remains unclear, ask which one to use.

Read the selected project's root `AGENTS.md` and any applicable directory
instructions. Follow its OKF guidance for routing questions, locating the
bundle, choosing templates, and applying the project's schema, link
conventions, and validation commands. If the instructions point to more
guidance, read the linked files. When the project supplies no OKF guidance,
check its documentation and validation scripts, then search for a capabilities
index or Markdown cards with `type: Capability`.

If a conversation has no project context, use any bundle or source the user
provides. For a project-specific question with no available source, ask for the
project or relevant files. For general OKF questions, answer directly. If a
project has no bundle, use its ordinary source and documentation for
investigation. Initialize a bundle only when the task calls for one.

## Read a capability

1. Read the bundle index or listing and open the best matching card first.
2. Follow replacement links for superseded cards. Use the source references or
   **Open these files** section as a starting point, then verify material claims
   against the target revision's implementation, tests, or configuration, even
   for stable cards. Expand the search when references are insufficient.
3. Use current source for code behavior. For a specific deployment or record,
   verify live state when available and identify anything you could not verify.

## When to update the wiki

Before finishing an implementation task in a project with an existing bundle,
update the affected card if the change makes it inaccurate or leaves out a
durable change in behavior. Check APIs, data contracts, user workflows,
permissions, and invariants. Add a card for a distinct new capability worth
documenting under the project's conventions. Keep the wiki edit with the
implementation change when possible. For read-only work, report stale cards
you find. If a required update is blocked, say what remains and why.

## Update or create a card

1. Verify changed behavior against source. Update the existing card or add one
   for a distinct capability. Follow the bundle's convention for retiring
   obsolete cards and updating provenance or timestamps.
2. Record observable behavior, relevant interfaces and permissions, key data
   boundaries, and invariants. Link related cards and cite a short list of
   project-relative source paths. Keep credentials, tokens, and personal data
   out of cards.
3. Follow the local template, or use the [starter card](templates/card.md) when
   the project has none. Update the index and change log where the bundle uses
   them. Run the configured validator when available. Otherwise, check required
   frontmatter and verify card and source references resolve.

## Read or record a decision

For a question about why a behavior was chosen, follow the capability card to
the decision record or search the project's decision log. Use dated evidence
to explain the original choice and current source to explain today's behavior.

When asked to record a durable decision, search the decision log or architecture
decision records for an existing entry first. Use the local template or capture
the context, agreed choice, consequences, and dated or commit-pinned evidence
where available. Keep credentials, tokens, and personal data out of the record.

Link the decision and affected cards in both directions. When a later decision
replaces it, preserve the earlier record and link to its replacement using the
project's supersession convention. Update the bundle index and change log where
used, and run the same validation as for card changes.

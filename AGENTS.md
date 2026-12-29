# Working in Portable Skill Factory

The [factory skill](SKILL.md) scaffolds repository indexes using the generator
in [resources/](resources/) and the project templates in [templates/](templates/).
The [OKF capabilities skill](skills/okf-capabilities/SKILL.md) is a standalone
package. Keep its instructions and bundled templates usable across projects.

When editing the OKF workflow, keep the [installation instructions](README.md#okf-capabilities)
and [project instructions starter](templates/AGENTS.md) aligned with the skill.
Project-specific paths, validators, and decision records belong in the adopting
repository. Check that documented paths and relative links resolve.

The [project bootstrap skill](skills/project-bootstrap/SKILL.md) coordinates existing
shared skills. Keep its README install and fallback instructions aligned, preserve
the factory as the index source of truth, and do not duplicate skill workflows.

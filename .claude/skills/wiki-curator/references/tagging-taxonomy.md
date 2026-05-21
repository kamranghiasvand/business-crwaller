# Tagging taxonomy

Use tags to support navigation, filtering, and agent retrieval. Prefer a small number of accurate tags.

## Type tags

- `#type/concept`: abstract concept or explanation.
- `#type/entity`: person, organization, product, customer, table, domain object, or named thing.
- `#type/api`: API, endpoint group, contract, or integration surface.
- `#type/workflow`: ordered process or operational flow.
- `#type/business-rule`: rule, policy, constraint, validation, or decision logic.
- `#type/decision`: explicit decision and rationale.
- `#type/source`: source summary page.

## Status tags

- `#status/draft`: newly created or incomplete.
- `#status/verified`: source-backed and reviewed enough for use.
- `#status/needs-review`: uncertain, conflicting, incomplete, or missing provenance.
- `#status/deprecated`: superseded but preserved for history.

## Confidence tags

- `#confidence/high`: directly supported by reliable source.
- `#confidence/medium`: supported but may require interpretation.
- `#confidence/low`: inferred, incomplete, or ambiguous.

## Domain and system tags

Use lowercase kebab-case:

- `#domain/order-management`
- `#domain/customer-support`
- `#system/salesforce`
- `#system/orders-service`

Record new recurring tags in `metadata/tag-registry.md`.

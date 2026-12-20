# DATA DICTIONARY — Knowledge Module

- Jira: OD-09
- Add-on: `erp_knowledge_student`
- Platform: Odoo 19.0 Community
- Database: PostgreSQL 15
- Status: Target design specification, not implementation evidence.

## 1. Scope

This document specifies the target data models:

1. `erp.knowledge.article`
2. `erp.knowledge.article.version`
3. `erp.knowledge.topic`
4. `erp.knowledge.tag`
5. `erp.knowledge.article.link`
6. `erp.knowledge.reference`
7. `erp.knowledge.review.request`
8. `erp.knowledge.archive.request`
9. `erp.knowledge.feedback`
10. `erp.knowledge.source.case`
11. `erp.knowledge.source.case.note`
12. `erp.knowledge.ai.run`
13. `erp.knowledge.ai.proposal`
14. `erp.knowledge.ai.model`
15. `erp.knowledge.audit.log`

The design must be reviewed against `docs/SRS.md` and `docs/ROLE_MATRIX.md`.

## 2. Common conventions

All custom business models must include:

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Odoo provides native audit fields: `create_uid`, `create_date`, `write_uid`, and `write_date`. Do not redefine them.

Use archive/deactivate instead of deleting business records with history. Avoid cascade deletion where it could remove audit evidence.

In this document:
- Required: field is mandatory.
- Copy: copied when duplicating a record.
- Index: database index is recommended.
- Store: persisted in the database.
- Ondelete: behavior when the related record is deleted.
- `—`: not applicable.

## 3. Model: erp.knowledge.topic

Purpose: hierarchical classification of knowledge articles.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| name | Char | Yes | Yes | Yes | Yes | — |
| code | Char | Yes | No | Yes | Yes | — |
| description | Text | No | Yes | No | Yes | — |
| parent_id | Many2one | No | Yes | Yes | Yes | topic / restrict |
| child_ids | One2many | No | — | No | Yes | parent_id |
| active | Boolean | Yes | Yes | Yes | Yes | — |
| sequence | Integer | No | Yes | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Constraints:
- Topic code must be unique within a company.
- A topic cannot be its own parent.
- A topic cannot select one of its descendants as parent.
- Topics in use must not be physically deleted.

## 4. Model: erp.knowledge.article

Purpose: main knowledge record containing metadata, owner, scope, and current version pointer.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| name | Char | Yes | Yes | Yes | Yes | — |
| code | Char | No | No | Yes | Yes | — |
| topic_id | Many2one | Yes | Yes | Yes | Yes | topic / restrict |
| parent_id | Many2one | No | Yes | Yes | Yes | article / restrict |
| owner_id | Many2one | Yes | No | Yes | Yes | res.users / restrict |
| author_id | Many2one | Yes | No | Yes | Yes | res.users / restrict |
| department_key | Char | No | No | Yes | Yes | — |
| department_name_snapshot | Char | No | No | No | Yes | — |
| scope | Selection | Yes | Yes | Yes | Yes | private, department, company |
| state | Selection | Yes | No | Yes | Yes | draft, published, archived |
| current_version_id | Many2one | No | No | Yes | Yes | article.version / restrict |
| lock_version | Integer | Yes | No | Yes | Yes | — |
| submitted_version_hash | Char | No | No | Yes | Yes | — |
| published_at | Datetime | No | No | Yes | Yes | — |
| archived_at | Datetime | No | No | Yes | Yes | — |
| archive_reason | Text | No | No | No | Yes | — |
| replacement_article_id | Many2one | No | No | Yes | Yes | article / restrict |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Business rules:
- `parent_id` defines the optional article hierarchy.
- Parent and child must satisfy compatible company and access scopes.
- An article cannot be its own parent or select one of its descendants.
- Parent changes must be validated server-side.
- New articles start in draft.
- Private articles are accessible only to their owner, subject to server-side checks.
- Department and Company scopes must validate company and department membership.
- Readers can access only authorized published/current articles.
- Scope changes require approval.
- Archiving records the reason, actor, time, and optional replacement article.
- Do not physically delete articles with history or references.

## 5. Model: erp.knowledge.article.version

Purpose: immutable content snapshots and version history.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| article_id | Many2one | Yes | No | Yes | Yes | article / restrict |
| version_no | Integer | Yes | No | Yes | Yes | — |
| title_snapshot | Char | Yes | No | No | Yes | — |
| content_markdown | Text | Yes | No | No | Yes | — |
| content_html | Html | No | No | No | Yes | — |
| snapshot_hash | Char | Yes | No | Yes | Yes | — |
| state | Selection | Yes | No | Yes | Yes | draft, pending_review, approved, current, historical, rejected |
| change_reason | Text | No | No | No | Yes | — |
| submitted_by | Many2one | No | No | Yes | Yes | res.users / restrict |
| submitted_at | Datetime | No | No | Yes | Yes | — |
| reviewer_id | Many2one | No | No | Yes | Yes | res.users / set null |
| reviewed_at | Datetime | No | No | Yes | Yes | — |
| review_reason | Text | No | No | No | Yes | — |
| approved_by | Many2one | No | No | Yes | Yes | res.users / restrict |
| published_at | Datetime | No | No | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Business rules:
- `(article_id, version_no)` must be unique.
- Submitted snapshots are immutable.
- Rejected versions and rejection reasons remain in history.
- When a new version becomes current, the old current version becomes historical.
- Restoring an old version creates a new revision; it does not modify the old snapshot.
- A pending version does not replace the currently published version.

## 6. Model: erp.knowledge.article.link

Purpose: link knowledge articles to other articles or reference sources.

Canonical model name:
- Use `erp.knowledge.article.link`, as specified by the SRS and ROLE_MATRIX.
- The Jira label `erp.knowledge.link` refers to the same relationship.
- Do not create a duplicate model.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| name | Char | No | Yes | No | Yes | — |
| source_article_id | Many2one | Yes | No | Yes | Yes | article / restrict |
| target_article_id | Many2one | No | No | Yes | Yes | article / restrict |
| target_type | Selection | Yes | Yes | Yes | Yes | article, attachment, document, case, url |
| target_model | Char | No | No | Yes | Yes | — |
| target_res_id | Integer | No | No | Yes | Yes | — |
| target_url | Char | No | No | No | Yes | — |
| relation_type | Selection | Yes | Yes | Yes | Yes | — |
| description | Text | No | Yes | No | Yes | — |
| active | Boolean | Yes | Yes | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Business rules:
- Links do not grant access to their targets.
- Recheck ACL and state when opening a target.
- Archived or unauthorized targets must not expose metadata.
- Do not create replacement models for native attachments or Documents records.

## 7. Model: erp.knowledge.feedback

Purpose: store helpful/unhelpful feedback for an article version.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| article_id | Many2one | Yes | No | Yes | Yes | article / restrict |
| version_id | Many2one | Yes | No | Yes | Yes | article.version / restrict |
| user_id | Many2one | Yes | No | Yes | Yes | res.users / restrict |
| is_helpful | Boolean | Yes | No | Yes | Yes | — |
| reason | Text | No | Yes | No | Yes | — |
| feedback_at | Datetime | Yes | No | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Business rules:
- One current feedback per user/article; the user may update it.
- Feedback must reference a specific version.
- Feedback must not automatically modify, archive, or publish an article.
- Unhelpful feedback may notify the article owner.
- Feedback can be used for training only after permission and label-quality checks.

## 8. Model: erp.knowledge.source.case

Purpose: adapter/projection for resolved source cases used by AI-02. It does not replace the original Helpdesk or source-system record.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| name | Char | Yes | Yes | Yes | Yes | — |
| source_system | Char | Yes | No | Yes | Yes | — |
| source_model | Char | Yes | No | Yes | Yes | — |
| source_record_id | Char | Yes | No | Yes | Yes | — |
| source_data_version | Char | Yes | No | Yes | Yes | — |
| business_key | Char | Yes | No | Yes | Yes | — |
| department_key | Char | No | No | Yes | Yes | — |
| department_name_snapshot | Char | No | No | No | Yes | — |
| owner_id | Many2one | No | No | Yes | Yes | res.users / set null |
| assignee_id | Many2one | No | No | Yes | Yes | res.users / set null |
| closed | Boolean | Yes | No | Yes | Yes | — |
| outcome_confirmed | Boolean | Yes | No | Yes | Yes | — |
| confirmed_result | Text | No | No | No | Yes | — |
| publish_permission | Boolean | Yes | No | Yes | Yes | — |
| contains_personal_data | Boolean | Yes | No | Yes | Yes | — |
| cutoff | Datetime | Yes | No | Yes | Yes | — |
| source_checksum | Char | No | No | Yes | Yes | — |
| last_synced_at | Datetime | No | No | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Business rules:
- Only closed cases with confirmed outcomes and `publish_permission = true` are eligible for AI-02.
- The authoritative source version must match the AI run snapshot at enqueue, worker execution and proposal acceptance.
- A changed source version or revoked publish permission expires the affected run and proposal; stale proposals cannot create draft articles.
- The requester must have permission to read the source case.
- Source-case access is independent from Knowledge access.
- AI must never modify the original source record.
- Source changes invalidate AI runs based on an outdated version.
- Do not put personal data or customer content in the repository or external AI services.
- Helpdesk availability must be verified; do not assume it is installed in Odoo 19 Community.

## 9. Model: erp.knowledge.ai.run

Purpose: manage AI requests, snapshots, queue execution, model versions, and results.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| name | Char | Yes | No | Yes | Yes | — |
| run_type | Selection | Yes | No | Yes | Yes | knowledge_search, case_proposal |
| request_id | Char | Yes | No | Yes | Yes | — |
| idempotency_key | Char | Yes | No | Yes | Yes | — |
| business_key | Char | Yes | No | Yes | Yes | — |
| correlation_id | Char | No | No | Yes | Yes | — |
| requester_id | Many2one | Yes | No | Yes | Yes | res.users / restrict |
| source_case_id | Many2one | No | No | Yes | Yes | source.case / restrict |
| question | Text | No | No | No | Yes | — |
| input_snapshot | Text | Yes | No | No | Yes | — |
| input_snapshot_hash | Char | Yes | No | Yes | Yes | — |
| cutoff | Datetime | Yes | No | Yes | Yes | — |
| model_name | Char | Yes | No | Yes | Yes | — |
| model_version | Char | Yes | No | Yes | Yes | — |
| state | Selection | Yes | No | Yes | Yes | requested, queued, running, proposed, abstained, failed, accepted, rejected, expired |
| queued_at | Datetime | No | No | Yes | Yes | — |
| started_at | Datetime | No | No | Yes | Yes | — |
| finished_at | Datetime | No | No | Yes | Yes | — |
| timeout_seconds | Integer | Yes | No | No | Yes | — |
| retry_count | Integer | Yes | No | No | Yes | — |
| error_code | Char | No | No | Yes | Yes | — |
| error_message | Text | No | No | No | Yes | — |
| result_metadata | Text | No | No | No | Yes | — |
| abstained | Boolean | Yes | No | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

### AI run request identity rules

- `request_id` uniquely identifies an individual API request attempt.
- `idempotency_key` identifies one logical operation and must be reused across retries.
- `business_key` identifies the underlying business operation or source record.
- `correlation_id` optionally groups related requests and retry attempts.
- A retry must use a new `request_id` while preserving the original
  `idempotency_key` and `business_key`.

Business rules:
- `input_snapshot` is immutable and includes question, context, permissions, source versions, and cutoff.
- Workers must recheck ACL and source validity before execution.
- Odoo must recheck ACL and state before returning results.
- Retries must not create duplicate side effects.
- Temporary failures may be retried according to policy.
- Permission failures and expired sources must not be retried to bypass access control.
- The model may abstain when evidence is insufficient.
- No external API, cloud fallback, or Internet data transfer is allowed.
- Workers must execute under the requester's access context, not bypass ACL with `sudo()`.

## 10. Model: erp.knowledge.ai.proposal

Purpose: store AI-generated knowledge proposals. AI-02 uses four sections: Problem, Conditions, Resolution, and Limitations.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| name | Char | Yes | No | Yes | Yes | — |
| run_id | Many2one | Yes | No | Yes | Yes | ai.run / restrict |
| source_case_id | Many2one | Yes | No | Yes | Yes | source.case / restrict |
| problem | Text | Yes | No | No | Yes | — |
| conditions | Text | Yes | No | No | Yes | — |
| resolution | Text | Yes | No | No | Yes | — |
| limitations | Text | Yes | No | No | Yes | — |
| citations | Text | Yes | No | No | Yes | — |
| match_explanation | Text | No | No | No | Yes | — |
| redaction_report | Text | Yes | No | No | Yes | — |
| warnings | Text | No | No | No | Yes | — |
| grounding_status | Selection | Yes | No | Yes | Yes | valid, warning, abstained, invalid |
| state | Selection | Yes | No | Yes | Yes | proposed, accepted, rejected, expired |
| reviewer_id | Many2one | No | No | Yes | Yes | res.users / set null |
| decision_reason | Text | No | No | No | Yes | — |
| accepted_article_id | Many2one | No | No | Yes | Yes | article / restrict |
| accepted_at | Datetime | No | No | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Business rules:
- Every proposal must reference its AI run and source.
- Every factual claim must cite a source record/span.
- Missing or contradictory evidence must trigger a warning or abstention.
- Store a redaction report and prevent unauthorized personal data from leaking.
- Only an authorized article creator may accept a proposal.
- Acceptance creates a draft only; it never publishes automatically.
- Accepting a proposal must not modify the original source case.

## 11. SQL constraints

Use `models.Constraint` in Odoo 19.

```python
_unique_topic_code = models.Constraint(
    'UNIQUE(company_id, code)',
    'Topic code must be unique within a company.',
)

_unique_ai_idempotency_key = models.Constraint(
    'UNIQUE(company_id, idempotency_key)',
    'Idempotency key must be unique within a company.',
)


_unique_source_case_business_key = models.Constraint(
    'UNIQUE(company_id, business_key)',
    'Source case business key must be unique within a company.',
)

_unique_source_case_version = models.Constraint(
    'UNIQUE(source_system, source_record_id, source_data_version)',
    'A source record version must be unique within its source system.',
)

_unique_ai_request_id = models.Constraint(
    'UNIQUE(request_id)',
    'AI request ID must be unique.',
)

_unique_feedback_user_article = models.Constraint(
    'UNIQUE(user_id, article_id)',
    'A user can have only one current feedback per article.',
)

_unique_article_version = models.Constraint(
    'UNIQUE(article_id, version_no)',
    'Version number must be unique within an article.',
)
```
## 12. Tree cycle prevention

Topic and article hierarchies must not contain cycles.

Validation requirements:
- A record cannot be its own parent.
- A record cannot select one of its descendants as its parent.
- Parent and child must belong to compatible company scopes.
- Parent changes must be validated on the server.
- Validation must run when `parent_id` changes.
- Invalid hierarchy changes must be rejected with a clear error message.

Implementation guidance:
- Use `@api.constrains('parent_id')`.
- Traverse the parent chain to detect whether the current record is reached again.
- Apply the same validation to topic and article hierarchies.
- Do not rely only on form-view restrictions.

## 13. Snapshot and version conflict protection

The approval process must protect the submitted content snapshot.

Requirements:
- Store `lock_version` on the article to track changes.
- Store `submitted_version_hash` when submitting a version for review.
- The submitted snapshot must remain immutable.
- Before approval, compare the submitted snapshot with the current expected version.
- If the content has changed unexpectedly, reject the approval operation and report a version conflict.
- Use a database transaction and row-level locking or optimistic concurrency control.
- A pending version must never replace the currently published version.
- `current_version_id` must reference a version whose `article_id` is the
  same article; validate this server-side with a constraint on
  `current_version_id`.
- After approval, the new version becomes current and the previous current version becomes historical.
- Keep the previous published version available until the new version is successfully approved.

## 14. Indexes and performance

Recommended indexes:
- Article: `state`, `topic_id`, `author_id`, `company_id`.
- Article: `scope`, `published_at`, `write_date`.
- Article version: `article_id`, `state`, `version_no`.
- Topic: `parent_id`, `company_id`, `active`.
- Feedback: `article_id`, `user_id`, `company_id`.
- Source case: `source_system`, `source_record_id`, `state`, `company_id`.
- AI run: `request_id`, `business_key`, `state`, `create_date`.
- AI proposal: `run_id`, `source_case_id`, `state`, `company_id`.

Performance rules:
- Add indexes only for frequently searched or joined fields.
- Avoid unnecessary indexes on large text fields.
- Use pagination for article and AI run lists.
- Avoid loading complete article content in list views.
- Search and retrieval must apply access control before returning results.
- Performance must be tested with representative data volumes.

## 15. Security and access control

Main security roles:
- Knowledge Reader: read authorized published knowledge.
- Knowledge Author: create and manage own drafts.
- Knowledge Editor/Approver: review and approve submitted versions.
- Knowledge Manager: manage configuration and authorized knowledge operations.

Security requirements:
- Every custom model must have appropriate ACLs and record rules.
- Apply company, department, and private scope restrictions.
- Private content is accessible only to its authorized owner.
- Reader access must not expose draft, pending, archived, or unauthorized content.
- Reviewers must not approve their own submissions.
- Links and citations must not grant access to their target records.
- Recheck access when opening an article, attachment, source case, or AI result.
- Do not use unrestricted `sudo()` to bypass access control.
- Deletion is restricted; use archive operations where applicable.
- All important state transitions must be auditable.

## 16. Integrations and native model reuse

Integration principles:
- Reuse native Odoo models when the required application is installed.
- Use `res.users`, `res.company`, `mail.message`, and `ir.attachment` where appropriate.
- Documents integration must not assume the Enterprise Documents application is installed.
- Helpdesk integration must be optional and must verify module availability.
- Use `erp.knowledge.source.case` as the controlled adapter for external or internal source cases.
- AI services must communicate through authenticated internal APIs.
- AI must not directly modify or publish knowledge articles.
- AI acceptance creates a draft article or proposal for human review.

Canonical model name:
- Use `erp.knowledge.article.link` as the canonical model name, following SRS and ROLE_MATRIX.md.
- The Jira label `erp.knowledge.link` refers to the same relationship.
- Do not implement duplicate models.

No external AI services:
- Do not send internal data to public AI APIs.
- Do not use cloud fallback, external telemetry, or remote inference.
- All AI processing must remain within the approved internal network.

## 17. Requirements traceability

| Requirement | Main models | Expected capability |
|---|---|---|
| KNW-RQ-CORE-01 | topic, article, tag | Create and manage knowledge |
| KNW-RQ-CORE-02 | article, article.version, review.request, archive.request | Review, publish and archive versions |
| KNW-RQ-CORE-03 | article, topic, article.link, reference | Organize and link knowledge |
| KNW-RQ-CORE-04 | article, tag, article.link, feedback | Search and provide feedback |
| KNW-RQ-CORE-05 | article.version, audit.log | Version history and audit |
| KNW-AI-01 | ai.run, ai.proposal, ai.model | Internal knowledge retrieval |
| KNW-AI-02 | source.case, source.case.note, ai.run, ai.proposal, ai.model | Generate grounded knowledge proposals |

Acceptance notes:
- Every requirement must be covered by corresponding model fields, actions, and security rules.
- AI retrieval must only return authorized knowledge.
- AI-generated proposals require human review.
- Archived and unauthorized knowledge must not be returned as valid AI sources.
- Requirement targets must be verified through tests; documentation alone does not prove implementation.

## 18. Decisions requiring project confirmation

The following decisions must be confirmed before implementation:

1. Whether article and topic hierarchy use the same company-scope rules.

2. Whether feedback history must be preserved or only the latest feedback is stored.

3. Final source-case integration strategy for Documents and Helpdesk.

4. Final AI service authentication, timeout, retry, and queue configuration.

5. Final retention policy for AI runs, proposals, audit records, and archived versions.

6. Final field definitions and XML IDs must be aligned with the approved SRS and security matrix.

These decisions must be reviewed by the project leader and relevant developers before implementation.

## 19. SRS alignment amendments

This section supplements earlier model definitions and takes precedence
where an earlier description conflicts with SRS or ROLE_MATRIX.

### 19.1 Canonical model names and Odoo Community compatibility

The canonical article relationship model is
`erp.knowledge.article.link`, as specified by SRS and ROLE_MATRIX.
The older Jira label `erp.knowledge.link` refers to the same concept.
Do not create a duplicate model.

Odoo 19 Community compatibility:
- The Knowledge add-on must not require `hr.department` to be installed.
- Do not declare a mandatory Many2one dependency on `hr.department`.
- Use a stable `department_key` and `department_name_snapshot` for
  department scope, or an approved adapter mapping.
- Apply this approach to articles and source cases.
- A department name alone must never grant access. Authorization must
  validate the user's department membership through a trusted mapping.
- An HR adapter may map the stable key to `hr.department` when HR is
  installed.

### 19.2 Model: erp.knowledge.tag

Purpose: reusable tags for classifying knowledge articles.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| name | Char | Yes | Yes | Yes | Yes | — |
| code | Char | Yes | Yes | Yes | Yes | — |
| description | Text | No | Yes | No | Yes | — |
| active | Boolean | Yes | Yes | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Article-tag membership must use a Many2many relation or an explicit
relation table. Tags do not grant access to articles.
Tag changes must not modify article scope or publication state.


### 19.3 Model: erp.knowledge.reference

Purpose: references attached to an article or a specific version.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| article_id | Many2one | Yes | No | Yes | Yes | article / restrict |
| version_id | Many2one | No | No | Yes | Yes | article.version / restrict |
| reference_type | Selection | Yes | Yes | Yes | Yes | file, article, case, link |
| name | Char | Yes | Yes | Yes | Yes | — |
| target_model | Char | No | No | Yes | Yes | — |
| target_res_id | Integer | No | No | Yes | Yes | — |
| attachment_id | Many2one | No | No | Yes | Yes | ir.attachment / restrict |
| target_url | Char | No | No | No | Yes | — |
| source_version | Char | No | No | Yes | Yes | — |
| description | Text | No | Yes | No | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

A reference identifies a source but does not grant access to it.
Check source ACL independently whenever a reference is opened.
Version-specific references must remain associated with their original
version and must not silently point to a newer version.

### 19.4 Model: erp.knowledge.review.request

Purpose: preserve review submissions and decisions.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| article_id | Many2one | Yes | No | Yes | Yes | article / restrict |
| version_id | Many2one | Yes | No | Yes | Yes | article.version / restrict |
| submitter_id | Many2one | Yes | No | Yes | Yes | res.users / restrict |
| reviewer_id | Many2one | No | No | Yes | Yes | res.users / restrict |
| submitted_snapshot | Text | Yes | No | No | Yes | — |
| snapshot_hash | Char | Yes | No | Yes | Yes | — |
| submitted_scope | Selection | Yes | No | Yes | Yes | private, department, company |
| proposed_scope | Selection | Yes | No | Yes | Yes | private, department, company |
| state | Selection | Yes | No | Yes | Yes | pending, approved, rejected, cancelled |
| decision_reason | Text | No | No | No | Yes | — |
| submitted_at | Datetime | Yes | No | Yes | Yes | — |
| decided_at | Datetime | No | No | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Create review requests through the submission action, not unrestricted
direct creation. The submitted snapshot must be immutable.
An assigned reviewer may access only the snapshot assigned to them.
A reviewer must not approve their own submission, including when they
also hold the Manager role. Preserve decisions and reasons.


### 19.5 Model: erp.knowledge.archive.request

Purpose: preserve archive requests and their decisions.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| article_id | Many2one | Yes | No | Yes | Yes | article / restrict |
| version_id | Many2one | Yes | No | Yes | Yes | article.version / restrict |
| requester_id | Many2one | Yes | No | Yes | Yes | res.users / restrict |
| reason | Text | Yes | No | No | Yes | — |
| replacement_article_id | Many2one | No | No | Yes | Yes | article / restrict |
| state | Selection | Yes | No | Yes | Yes | pending, approved, rejected, cancelled |
| decider_id | Many2one | No | No | Yes | Yes | res.users / restrict |
| decision_reason | Text | No | No | No | Yes | — |
| requested_at | Datetime | Yes | No | Yes | Yes | — |
| decided_at | Datetime | No | No | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Create requests through the archive-request action.
The requester must not approve their own request.
Archiving preserves article and version history; it is not physical deletion.

- For department- or company-scoped articles, validate the requester's
  authorization against the article's current scope when submitting and
  deciding the request.
- Revalidate the article's scope and the decision-maker's authorization
  before approval; reject the request if the scope or access rights changed.


### 19.6 Model: erp.knowledge.source.case.note

Purpose: preserve individual source spans used by AI-02 proposals.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| source_case_id | Many2one | Yes | No | Yes | Yes | source.case / restrict |
| sequence | Integer | Yes | Yes | Yes | Yes | — |
| content | Text | Yes | No | No | Yes | — |
| note_type | Selection | Yes | Yes | Yes | Yes | failed_step, confirmed_step, cause, customer_info |
| source_timestamp | Datetime | No | No | Yes | Yes | — |
| author_name_snapshot | Char | No | No | No | Yes | — |
| source_note_id | Char | No | No | Yes | Yes | — |
| is_redacted | Boolean | Yes | No | Yes | Yes | — |
| redaction_reason | Text | No | No | No | Yes | — |
| source_data_version | Char | Yes | No | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Each note is an individually traceable source span.
Only controlled import or a verified adapter may create or update notes.
Knowledge and AI must not modify the original source record.
Source-note access requires both parent-case access and note-level checks.


### 19.7 Model: erp.knowledge.ai.model

Purpose: internal registry of trained and evaluated AI models.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| name | Char | Yes | No | Yes | Yes | — |
| model_code | Char | Yes | No | Yes | Yes | — |
| task_type | Selection | Yes | No | Yes | Yes | retrieval, generation |
| model_version | Char | Yes | No | Yes | Yes | — |
| backbone | Char | Yes | No | No | Yes | — |
| checkpoint_path | Char | Yes | No | No | Yes | — |
| checksum | Char | Yes | No | Yes | Yes | — |
| config_snapshot | Text | No | No | No | Yes | — |
| dataset_version | Char | No | No | Yes | Yes | — |
| evaluation_summary | Text | No | No | No | Yes | — |
| status | Selection | Yes | No | Yes | Yes | draft, evaluated, deployed, retired |
| deployed_at | Datetime | No | No | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

The registry must identify the exact model artifact and checksum used by
each AI run. Model files and credentials must not be stored in Git.
Business roles have no direct CRUD access to model registry records.
Changes must go through controlled system operations.

### 19.8 Model: erp.knowledge.audit.log

Purpose: append-only audit evidence for sensitive operations.

| Field | Type | Required | Copy | Index | Store | Relation / Ondelete |
|---|---|---|---|---|---|---|
| event_type | Char | Yes | No | Yes | Yes | — |
| actor_id | Many2one | No | No | Yes | Yes | res.users / restrict |
| model_name | Char | Yes | No | Yes | Yes | — |
| record_res_id | Integer | No | No | Yes | Yes | — |
| operation | Selection | Yes | No | Yes | Yes | create, update, submit, approve, reject, archive, accept, expire |
| before_snapshot | Text | No | No | No | Yes | — |
| after_snapshot | Text | No | No | No | Yes | — |
| reason | Text | No | No | No | Yes | — |
| correlation_id | Char | No | No | Yes | Yes | — |
| event_at | Datetime | Yes | No | Yes | Yes | — |
| company_id | Many2one | Yes | No | Yes | Yes | res.company / restrict |

Audit records are append-only. Business roles must not directly create,
update, or delete audit records. Write through controlled server-side
operations. Manager reporting must be filtered by authorized scope.
Do not store secrets or unnecessary personal data in snapshots.


### 19.9 AI run and proposal security requirements

AI run:
- Store an immutable input snapshot and its hash.
- `idempotency_key` identifies one logical operation and is unique within a company; all retries of that operation must reuse the same key.
- `request_id` uniquely identifies an individual API request.
- `business_key` identifies the underlying business operation or source record and is not a substitute for `idempotency_key`.
- Store `requester_id`, `task_type`, `idempotency_key`,
  `correlation_id`, model version, source version and cutoff.
- Enforce idempotency with a database uniqueness constraint.
- Record retry count, timeout, error information and lifecycle timestamps.
- Before processing, the worker must re-check the requester's current
  access rights and permitted company/department scope.
- The worker must use normal ORM access checks and must not use
  unrestricted `sudo()` to bypass ACLs or record rules.
- For AI-02, verify that the source case is closed, its outcome is
  confirmed, `publish_permission` is true and the source version
  still matches the request snapshot.
- Re-check authorization and source version before returning or
  applying a result. If access or source validity changes, expire
  or stop the run.

AI proposal:
- For AI-01, preserve each result's article/version reference,
  source span or chunk reference, rank/score and `match_explanation`.
- `match_explanation` must identify the actual source passage that
  supports the match. It must not invent facts or describe a similarity
  score as a probability of correctness.
- For AI-02, preserve structured problem, conditions, resolution
  and limitations, with source spans supporting each factual claim.
- Store redaction report, warnings, grounding status, source version,
  decision and decision reason.
- Acceptance must re-check authorization, `publish_permission`
  and source version.
- Acceptance creates a draft only. AI must never publish an article.
- Use an atomic transaction and idempotent acceptance so repeated
  or concurrent requests cannot create duplicate drafts.
- Never overwrite a draft that another user has edited.


### 19.10 Markdown rendering and content sanitization

Article content is stored as the original Markdown source.
The server converts Markdown to HTML and sanitizes the generated HTML
before it is stored or displayed.

The sanitizer must use an explicit allowlist for supported elements:
headings, paragraphs, lists, tables, code blocks, blockquotes,
emphasis, horizontal rules, links and images from internal attachments.

The sanitizer must:
- Remove script, iframe, object, embed and form elements.
- Remove event-handler attributes such as `onclick`.
- Reject dangerous URL schemes such as `javascript:`.
- Escape raw HTML supplied in Markdown so it is displayed as text.
- Block remote images and allow only authorized internal attachments.
- Apply the same sanitization to article views, previews and version
  snapshots on the server side.

Tests must verify that malicious HTML, event attributes, dangerous
links and remote images cannot execute or load in any article view.

### 19.11 Source case integrity and uniqueness

The source case business key consists of source system,
source record ID and source data version.
A database-level unique constraint must prevent duplicate source cases
for the same business key within the applicable company scope.

Only closed source cases with confirmed outcomes and explicit
publish permission are eligible for AI-02 processing.

A source version change must invalidate or expire AI runs and proposals
that were created from an older version.

Knowledge and AI must never modify the original source record.
Source access must be checked independently from Knowledge article
creation permissions. An adapter must provide verifiable source record
IDs, request or event IDs and source data versions.

Unverified adapter data must remain pending and must not be presented
as completed end-to-end integration evidence.

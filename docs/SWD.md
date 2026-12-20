# Software Design Document (SWD)

**Project:** UTH Knowledge Management
**Module:** `erp_knowledge_student`
**Platform:** Odoo 19.0 Community
**Database:** PostgreSQL 15
**Task:** OD-09

## 1. Purpose and scope

This document describes the software architecture, workflows, internal AI APIs, integrations, and security design of the Knowledge Management module.

The design covers:
- Knowledge article management.
- Article review and publication.
- Version history and archive.
- Knowledge search and feedback.
- Internal AI knowledge retrieval (KNW-AI-01).
- Internal AI knowledge proposal generation (KNW-AI-02).

## 2. System architecture

### 2.1 Architecture diagram

```mermaid
flowchart TD
    U[User Browser] --> O[Odoo 19 Community]
    O --> M[erp_knowledge_student]
    M --> DB[(PostgreSQL 15)]
    M --> Q[Internal Job Queue]
    Q --> W[AI Worker]
    W --> AI[Local AI Inference Server]
    AI --> W
    W --> DB
    DB --> M
    M --> O
    O --> U
```
### 2.2 Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    ERP_KNOWLEDGE_TOPIC ||--o{ ERP_KNOWLEDGE_ARTICLE : classifies
    ERP_KNOWLEDGE_ARTICLE ||--o{ ERP_KNOWLEDGE_ARTICLE_VERSION : versions
    ERP_KNOWLEDGE_ARTICLE ||--o{ ERP_KNOWLEDGE_ARTICLE_LINK : links
    ERP_KNOWLEDGE_ARTICLE ||--o{ ERP_KNOWLEDGE_REFERENCE : references
    ERP_KNOWLEDGE_ARTICLE ||--o{ ERP_KNOWLEDGE_REVIEW_REQUEST : reviews
    ERP_KNOWLEDGE_ARTICLE ||--o{ ERP_KNOWLEDGE_ARCHIVE_REQUEST : archives
    ERP_KNOWLEDGE_ARTICLE ||--o{ ERP_KNOWLEDGE_FEEDBACK : feedback
    ERP_KNOWLEDGE_ARTICLE }o--o{ ERP_KNOWLEDGE_TAG : tagged
    ERP_KNOWLEDGE_SOURCE_CASE ||--o{ ERP_KNOWLEDGE_SOURCE_CASE_NOTE : notes
    ERP_KNOWLEDGE_SOURCE_CASE o|--o{ ERP_KNOWLEDGE_AI_RUN : source
    ERP_KNOWLEDGE_AI_RUN ||--o{ ERP_KNOWLEDGE_AI_PROPOSAL : produces
    ERP_KNOWLEDGE_AI_MODEL ||--o{ ERP_KNOWLEDGE_AI_RUN : model
```
## 3. Article lifecycle

### 3.1 Article state diagram

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Published: Publish approved content
    Published --> Archived: Archive
    Archived --> [*]
```
### 3.2 Article version state diagram

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> PendingReview: Submit
    PendingReview --> Approved: Approve
    PendingReview --> Rejected: Reject
    Rejected --> [*]
    Approved --> Current: Activate version
    Current --> Historical: New version activated
    Historical --> [*]
```
## 4. AI lifecycle

### 4.1 AI Run state diagram

```mermaid
stateDiagram-v2
    [*] --> Requested
    Requested --> Queued
    Queued --> Running
    Running --> Proposed
    Running --> Abstained
    Running --> Failed
    Failed --> Queued: Retry allowed
    Proposed --> Accepted
    Proposed --> Rejected
    Proposed --> Expired
    Abstained --> [*]
    Accepted --> [*]
    Rejected --> [*]
    Expired --> [*]
```
## 5. Internal AI API contracts

### 5.1 Common API rules

- API communication uses the approved internal network only.
- Service-to-service authentication is mandatory.
- Use JSON request and response payloads.
- Every request includes a unique `request_id`.
- Every request includes a `schema_version`.
- Every request includes a business key for idempotency.
- The AI service returns its `model_version`.
- Odoo remains responsible for authorization and business decisions.
- The AI server must not directly modify Odoo database records.
- The AI server must not call external services.

### 5.2 Common request metadata

| Field | Type | Description |
|---|---|---|
| schema_version | string | API contract version |
| request_id | string | Unique request identifier |
| business_key | string | Idempotency key |
| company_id | integer | Company context |
| cutoff | datetime | Snapshot cutoff time |
| input_snapshot_hash | string | Snapshot integrity hash |
| timeout_seconds | integer | Maximum processing time |
| model_version | string | Model version returned by server |

## 6. KNW-AI-01: Internal knowledge retrieval API

### 6.1 Purpose

This API retrieves relevant knowledge articles for an authorized user.

Odoo performs authorization and builds the input snapshot before sending the request.

### 6.2 Request example

```json
{
  "schema_version": "1.0",
  "request_id": "KNW-AI-01-REQ-0001",
  "business_key": "company-1-search-0001",
  "company_id": 1,
  "cutoff": "2026-12-20T05:00:00Z",
  "input_snapshot_hash": "sha256:example_hash",
  "timeout_seconds": 30,
  "question": "How to resolve a network connection issue?",
  "locale": "en",
  "input_snapshot": {
    "department_id": 10,
    "authorized_article_ids": [101, 102, 103],
    "source_versions": [
      {
        "article_id": 101,
        "version_id": 5
      }
    ]
  }
}
```
### 6.3 Response example

```json
{
  "schema_version": "1.0",
  "request_id": "KNW-AI-01-REQ-0001",
  "model_version": "retrieval-model-v1",
  "abstained": false,
  "reason": null,
  "candidates": [
    {
      "article_id": 101,
      "version_id": 5,
      "title": "Network troubleshooting",
      "snippet": "Check network configuration and connectivity.",
      "score": 0.91,
      "rank": 1,
      "citations": [
        {
          "source_id": 101,
          "version_id": 5,
          "chunk_id": "chunk-001"
        }
      ]
    }
  ]
}


```
### 6.4 Retrieval rules

- Only authorized, published and current articles may be retrieved.
- ACL filtering must happen before ranking and result presentation.
- Each candidate must include article and version identifiers.
- Each candidate must include a relevance score and rank.
- Citations must identify the supporting source and version.
- If evidence is insufficient, return `abstained: true`.
- Odoo must recheck access rights and version validity before displaying results.
- The AI service must not expose unauthorized article metadata.

## 7. KNW-AI-02: Knowledge proposal generation API

### 7.1 Purpose

This API generates a structured knowledge proposal from a closed and confirmed source case.

The generated proposal contains four sections:
- Problem
- Conditions
- Resolution
- Limitations

The AI service must use only authorized source data.

### 7.2 Request example

```json
{
  "schema_version": "1.0",
  "request_id": "KNW-AI-02-REQ-0001",
  "business_key": "case-500-v3",
  "company_id": 1,
  "cutoff": "2026-12-20T05:00:00Z",
  "input_snapshot_hash": "sha256:example_hash",
  "timeout_seconds": 60,
  "input_snapshot": {
    "source_case_id": 500,
    "source_system": "helpdesk",
    "source_record_id": "TICKET-500",
    "data_version": 3,
    "case_state": "closed",
    "outcome_confirmed": true,
    "source_text": "Sanitized and authorized case information."
  }
}
```

### 7.3 Response example

```json
{
  "schema_version": "1.0",
  "request_id": "KNW-AI-02-REQ-0001",
  "model_version": "generation-model-v1",
  "abstained": false,
  "proposal": {
    "problem": "The user experienced a network connection failure.",
    "conditions": "The device was connected to the internal network.",
    "resolution": "The network configuration was checked and corrected.",
    "limitations": "This solution applies to the documented environment."
  },
  "citations": [
    {
      "source_case_id": 500,
      "data_version": 3,
      "source_span": "Documented troubleshooting result."
    }
  ],
  "redaction_report": {
    "pii_detected": true,
    "pii_removed": true,
    "details": "Sensitive identifiers were removed."
  },
  "warnings": []
}
```

### 7.4 Proposal generation rules

- The source case must be closed and its outcome confirmed.
- The worker must recheck source permissions and data version.
- Every generated claim must have supporting citations.
- Missing or contradictory evidence must produce a warning or abstention.
- Personal and sensitive identifiers must be redacted.
- AI must never publish an article automatically.
- Accepting a proposal creates a draft article only.
- Odoo must recheck source access rights before accepting the proposal.

## 8. Timeout, retry and error handling

### 8.1 Timeout policy

- KNW-AI-01 uses a default timeout of 30 seconds.
- KNW-AI-02 uses a default timeout of 60 seconds.
- Timeout values must be configurable.
- A timeout must not be treated as a successful result.
- Odoo must record the failed AI run and its error details.

### 8.2 Retry policy

- Retry is allowed only for temporary infrastructure or service failures.
- Retry attempts must be limited.
- Use exponential backoff between retry attempts.
- A retry must reuse the original business key and request identity.
- Do not retry authorization failures or invalid source data.
- Duplicate requests must return the existing operation or result.

### 8.3 Error response example

```json
{
  "schema_version": "1.0",
  "request_id": "KNW-AI-01-REQ-0001",
  "error_code": "AI_SERVICE_UNAVAILABLE",
  "error_message": "The internal AI service is temporarily unavailable.",
  "retryable": true
}
```

### 8.4 Error handling rules

- Every failed request must be traceable by request_id.
- Error details must not expose private source content.
- Odoo must preserve the original input snapshot for audit.
- Failed jobs must not create or publish knowledge articles.
- Final failure must be visible to authorized users.

## 9. Integration event contracts

### 9.1 Common event structure

All integration events must use a common structure.

```json
{
  "event_id": "EVT-0001",
  "event_type": "helpdesk.ticket.closed",
  "occurred_at": "2026-12-20T05:00:00Z",
  "actor_id": 10,
  "company_id": 1,
  "source_system": "helpdesk",
  "source_record_id": "TICKET-500",
  "data_version": 3,
  "correlation_id": "CORR-0001"
}
```

### 9.2 Document events

- `document.created`
- `document.updated`
- `document.archived`

Each event must include the document identifier, company, source version and actor.

### 9.3 Helpdesk events

- `helpdesk.ticket.closed`
- `helpdesk.outcome.confirmed`
- `helpdesk.ticket.updated`

A closed ticket is not automatically an approved knowledge source. The outcome must be confirmed before it can be used by AI-02.

### 9.4 AI events

- `ai.run.queued`
- `ai.run.completed`
- `ai.run.failed`
- `ai.proposal.created`
- `ai.proposal.accepted`
- `ai.proposal.rejected`

Events must reference the AI run or proposal ID and its business key.

### 9.5 Notification integration

- Odoo uses `mail.thread` and `mail.message` for supported notifications.
- Authors are notified when their articles are approved or rejected.
- Reviewers are notified when review work is assigned.
- Notifications must not expose content to unauthorized users.
- Notifications do not replace server-side access control.


## 10. Security and access control

### 10.1 Authentication

- Users must authenticate through Odoo.
- The Knowledge module must use the authenticated Odoo user identity.
- Public users must not access internal Knowledge APIs.

### 10.2 Authorization

- Reader can access only published articles within their authorized scope.
- Author can create and manage their permitted draft articles.
- Editor or Approver can review and approve submitted articles within their assigned scope.
- Manager can manage Knowledge configuration according to assigned permissions.
- No role receives unrestricted access to private articles by default.

### 10.3 Record-level access control

- Odoo record rules must enforce company, department and private access scopes.
- Access checks must be performed on the server side.
- API, RPC, attachment, export and background-job access must follow the same authorization rules.
- AI retrieval must check source permissions before returning results.
- Links between articles must not grant access to restricted target articles.

### 10.4 Audit requirements

- Record important create, update, submit, approve, reject and archive actions.
- Store the actor, timestamp, affected record and action result.
- Preserve AI request snapshots and processing results for audit.
- Do not expose private content in error messages or logs.


## 11. Testing strategy

### 11.1 Unit testing

- Test article and article version state transitions.
- Test required fields and business constraints.
- Test topic hierarchy and circular reference prevention.
- Test AI request validation and idempotency keys.

### 11.2 Integration testing

- Test Odoo and internal AI worker communication.
- Test AI retrieval with authorized and unauthorized users.
- Test AI proposal generation using confirmed source cases.
- Test event publishing and notification integration.
- Test timeout, retry and failure handling.

### 11.3 Security testing

- Verify Reader, Author, Editor or Approver and Manager permissions.
- Verify company, department and private access scopes.
- Verify that unauthorized users cannot retrieve restricted content through APIs, RPC or attachments.
- Verify that article links do not bypass access control.
- Verify that background jobs recheck source permissions.

### 11.4 Acceptance testing

- Verify all KNW-RQ-CORE-01 to KNW-RQ-CORE-05 requirements.
- Verify KNW-AI-01 and KNW-AI-02 API contracts.
- Verify that AI-generated proposals never publish automatically.
- Verify that failed AI operations do not create or publish articles.
- Record test results and unresolved defects before release.

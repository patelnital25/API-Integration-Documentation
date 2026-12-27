# Coach workbook
Reveal one exercise at a time. Keep solutions hidden until the learner attempts it. Use PLAN.md scoring on the four numbered checks in each section. Ask for a short interview-style explanation at the end of each session.

## 1 · Find calls for a pilot
Start with only GET /interactions. Follow the summary, parameters, successful example and errors in that order. Introduce REST as a way to work with named resources over HTTP, the request and response protocol. Separate the server address from the route. Sketch the round trip before adding another route.
1. Select a filter for billing calls. Then distinguish required inputs and optional defaults.
2. Read a sample URL aloud. Separate method, base URL, path, query and, later, one required ID. Compare GET, POST, PUT, PATCH and DELETE using read, create, replace, partial change and removal scenarios. Identify which are supported here.
3. Annotate a request and response. Locate headers, body and status. Contrast a GET with the token form. Read JSON objects, arrays, strings, numbers, booleans and null using the examples.
4. Transfer to a fresh returns scenario. Explain what one page proves, how to recognize another page and how to distinguish empty success from an error. Predict whether the response includes playable audio.

## 2 · Diagnose partner onboarding
Use the README controls only as needed. Let the learner drive both clients. Compare API keys with OAuth client credentials, authentication with authorization and the client ID with its secret. Trace form fields and the bearer header. Discuss URL exposure in logs, header and body redaction, HTTPS and token lifetime.
1. Obtain access and retrieve a page in Swagger. Explain what authenticates the application.
2. Repeat in Postman, change limit and cursor, then retrieve a recording and speaker turns for one ID.
3. Try an absent token, reader credentials on media, an unknown ID and limit 0. Explain 400, 401, 403 and 404 from evidence. Renew an expired token.
4. Try simulate 429 and 500 separately. Recommend bounded retries, respect Retry-After and identify when to escalate. Compare a processing transcript with a missing asset.

## 3 · Design and document an API as a PM
Brief — Quality supervisors need every evaluation for a single call, including reviewer role, score out of 100 and completion time. Some calls have never been reviewed. Partners may lack evaluation access. Do not implement before review.
1. Role-play discovery with the partner. Identify the user, workflow, minimum data, volume, freshness, permissions, success measure and exclusions. Record assumptions separately. Compare extending interaction metadata with adding a dedicated endpoint. Defend a choice using client effort, response size, privacy and compatibility. Choose a resource, method, parameters, pagination policy and empty-result behavior. Compare design-first and code-first workflows.
2. Ask for a plain-English field table with types, requiredness, boundaries, descriptions and examples. Have AI show the same field as YAML indentation and JSON braces. Locate paths, components, schemas and security in the existing contract.
3. Learner dictates or visually edits a draft. Coach creates a separate preview, validates OpenAPI syntax and references with a validator and renders Swagger. Learner reviews success and error examples, then repairs one deliberately mismatched example.
4. Review as a new partner. Hand engineering a one-page design brief with the rationale, open questions and a requirement, expected behavior and test for each scenario including multiple reviews, no reviews, missing call and denied access. Agree on compatibility, ownership, version history, release checks and contract tests. Coach handles implementation and verifies live responses against the approved contract.

## 4 · Assess Twilio Voice
At session time verify current official documentation starting at https://www.twilio.com/docs/voice/api/recording and record dated citations. Never assume mock behavior applies. Separate documented facts, assumptions and questions for the provider.
1. Trace discovery, call linkage, metadata, audio and transcript availability. Document credential type, permissions, account boundaries, recording configuration, availability delay, deletion and retention dependencies.
2. Model 100,000 recorded calls per day. Assume five minutes each and a hypothetical 64 kbps stream, then vary both. Estimate average and peak requests per second at 4× peak, pages, per-record lookups, media bandwidth, concurrency and catch-up after a two-hour outage. Compare against confirmed limits and flag unknowns.
3. Compare incremental polling and webhook delivery. Design pagination, watermarks, overlap, duplicate handling, retries, reconciliation and monitoring for late recordings. Investigate versioning, backward compatibility and migration risk.
4. Present a launch recommendation with blockers, vendor questions, dependencies and measurable engineering criteria for completeness, latency, cost, recovery and access controls. Explain what a pilot must prove.

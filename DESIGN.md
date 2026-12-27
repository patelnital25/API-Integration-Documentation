# ConnectHub | Project brief
A retailer wants a quality team to review billing calls. A partner must discover completed contacts, join details by stable ID and acquire available media and speaker turns independently. Include a restricted partner, a delayed transcript and a missing recording to expose launch risks. Both clients can list every queue. A billing-only access policy would need additional enforcement before launch.

## Local architecture
```text
Product manager
  ├─ Browser → Swagger UI ← openapi.json
  └─ Postman desktop ← collection + local environment
                  ↓ HTTP on 127.0.0.1:8765 (both clients)
           Python standard library
             ├─ token and scope checks in memory
             └─ synthetic JSON fixtures + WAV recordings
```

## Partner data flow
```text
Client credentials → POST /oauth/token → temporary bearer token
Token → GET /interactions → IDs + next cursor → next page
                            └─ choose one ID
                               ├─ GET /interactions/{id} → metadata
                               ├─ GET /interactions/{id}/recording → WAV bytes
                               └─ GET /interactions/{id}/transcript → timed turns
```
Use static snapshots and repeatable failures for learning. No production calls, database, customer data or cloud account. Serve documentation locally. Keep the contract editable separately from behavior. Verify HTTP outcomes and examples before release. The five operations form the initial scope. Future contracts remain proposals until approved.

## Boundaries
Loopback HTTP, published dummy secrets, simulated scopes, process-local tokens and injected errors are for a single trusted learner. No production identity provider, tenant isolation, encryption in transit, consent enforcement, audit or real throttling. Never enter real credentials or recordings. The lab cannot establish vendor throughput or compliance.

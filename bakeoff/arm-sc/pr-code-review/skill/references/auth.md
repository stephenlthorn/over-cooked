# Authentication, authorization, and tenant isolation

Broken object-level authorization (BOLA, also called IDOR) is #1 on the OWASP API Security Top 10
(2023). It's easy to miss in review because the code looks correct: the endpoint *is*
authenticated, it just never asks whether this user may touch this object. In FastAPI the
question to ask of every route is: **which line stops another user from doing this?**

Contents:
1. Is the route protected at all? (FastAPI wiring)
2. Object-level authorization (BOLA / IDOR)
3. Tenant scoping
4. Function-level authorization (admin and destructive actions)
5. Property-level: mass assignment and response leaks
6. Tokens, secrets, signatures
7. Injection, SSRF, and abuse

## 1. Is the route protected at all?

In FastAPI, auth comes only from dependencies, which can be attached in four places: the route
parameter (`user = Depends(get_current_user)`), the route decorator (`dependencies=[...]`), the
`APIRouter(dependencies=[...])`, or `app.include_router(router, dependencies=[...])`.

- Compare a new `include_router` call with its siblings. If other admin routers are mounted with
  `dependencies=[Depends(require_admin)]` and the new one isn't, every route on it is open to any
  authenticated user (or anyone, if routes don't take a user either).
- A route that takes `user = Depends(get_current_user)` is **authenticated, not authorized**. It
  proves who the caller is, not that they're allowed.
- A path containing `admin` grants nothing by itself.
- Routes without any user dependency are public. Check that's intended, especially for routes
  that trigger expensive work (a public "rebuild everything" endpoint is a denial-of-service button).

## 2. Object-level authorization (BOLA / IDOR)

Every handler that receives an object identifier and reads or changes that object must scope the
lookup to the caller. Look for IDs in **all** inputs:
- path params (`/orders/{order_id}`),
- query params (`?account_id=`),
- **request body fields** (`body.order_id`, `body.project_id`): the most commonly missed, because
  the route path has no ID in it,
- IDs nested in lists in the body (bulk endpoints).

Red flags:
- `await session.get(Model, some_id)` followed by use, with no ownership comparison. `get` can't
  take a filter.
- `select(Model).where(Model.id == some_id)` without `Model.owner_id == user.id` (or tenant/org).
- Ownership checked on the parent but the child is fetched by its own ID without verifying it
  belongs to that parent (`/projects/{pid}/notes/{nid}` that loads the note by `nid` alone).
- Sequential integer IDs make enumeration trivial; UUIDs slow it down but are not authorization.

Fix: put the scope in the query (`where(Order.id == oid, Order.user_id == user.id)`), and return
404 for both "missing" and "not yours" so IDs can't be enumerated.

Consequence wording matters: say what an attacker gets. "Any logged-in user can read any order,
including other customers' totals and addresses, by iterating `order_id`" is actionable. "Missing
authorization check" is not.

## 3. Tenant scoping

In multi-tenant code, every query must carry the tenant filter, including joins, subqueries,
counts, exports, background jobs, and search.

- When a PR **changes** a scoping filter (account -> tenant, user -> org), it changes who sees
  what for every existing caller of that endpoint. Widening is a data-exposure decision: users
  in the same tenant but different accounts now see each other's rows. Ask whether it's intended
  and whether it should require a role, rather than silently widening an existing endpoint. If
  the description frames it as a new capability ("for the new admin view") but the diff changes the
  existing endpoint, that mismatch is the finding.
- Tenant ID must come from the authenticated principal, never from the request.
- New tables in multi-tenant schemas need the tenant column and the filter in every query that
  touches them.

## 4. Function-level authorization

Admin, support, and destructive operations (delete, refund, impersonate, export, resync, change
role) need a role/permission check, not just a logged-in user. Check each such route for
`require_admin`-style dependencies on the route, router, or include. Also check that a "delete"
handler handles the object not existing (`session.get` returning `None` then `session.delete(None)`
is a 500, not a 404).

## 5. Property-level: mass assignment and response leaks

- **Mass assignment**: request schemas that include fields the caller must not set (`role`,
  `is_admin`, `org_id`, `owner_id`, `price`, `status`, `balance`), or code that does
  `Model(**body.model_dump())`, `for k, v in body.model_dump().items(): setattr(obj, k, v)`, or
  `model_config = ConfigDict(extra="allow")`. Check the schema, not just the handler.
- **Response leaks**: a route without `response_model`, or one returning an ORM object through a
  schema that includes internal fields (`hashed_password`, tokens, other users' emails, internal
  notes). Adding a field to a shared `Out` schema leaks it from every endpoint that uses it.

## 6. Tokens, secrets, signatures

- `jwt.decode` must pin `algorithms=[...]` to what you issue. Never take the algorithm from the
  token header; never pass `options={"verify_signature": False}` outside tests. Check `exp`,
  and `aud`/`iss` if you issue for multiple audiences.
- Compare secrets, tokens, and HMACs with `hmac.compare_digest`, not `==`.
- Webhook signatures must be verified over the **raw** request body before parsing, with a
  timestamp tolerance against replay.
- Secrets, tokens, and full auth headers must not be logged or returned in error messages.
- Password reset / magic-link / invite tokens: single use, expiring, stored hashed, and compared
  in constant time.

## 7. Injection, SSRF, and abuse

- SQL built with f-strings or `.format` inside `text()` / `execute()` is injectable. Bound
  parameters fix values; identifiers (ORDER BY column, table names) can't be bound and need an
  allowlist.
- Server-side fetches of user-supplied URLs (webhook targets, image imports) can reach internal
  services and cloud metadata (169.254.169.254). Needs an allowlist or egress controls.
- Guessable secrets used as capabilities (short coupon codes, invite codes) need rate limiting on
  the endpoint that accepts them.
- CORS: reflecting arbitrary origins with `allow_credentials=True` lets any site make
  authenticated requests as the user.

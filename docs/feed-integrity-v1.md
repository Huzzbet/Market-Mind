# Feed integrity v1

- Static feed and editorial research timestamps must parse, cannot be more than five minutes in the future, and expire after seven days.
- Payload card collections must be arrays before being used.
- Scanner timestamps must parse, cannot be more than five minutes in the future, and are treated as stale after 36 hours.
- The UI status is no longer a blanket LIVE label for a feed that merely loaded successfully. LIVE requires confirmed scanner refresh and signal cards; otherwise editorial/feed availability is shown as unconfirmed.
- This is source-level validation only. It does not test upstream provider reliability, market-session timestamp correctness, Cloudflare deployment, or live browser behavior.

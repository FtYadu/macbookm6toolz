---
name: tracking-links
description: Generate and QA campaign UTM links for social ads, creator collaborations and newsletters.
---

# Tracking Links

1. Collect the canonical landing page, campaign, channel, placement and creative version. Reject credentials, personal identifiers, signed URLs and checkout links.

2. Use lowercase source and medium consistently. Choose one campaign slug across creatives and a unique content slug per variant. Run `python3 hub.py run utm 'https://example.org/shop' --source instagram --medium paid_social --campaign launch --content reel_a` with the actual values.

3. Parse the result. Verify destination, original non-tracking parameters, fragment and one copy of each intended tag. Remove stale optional tags from the source URL before generating new links.

4. Return a placement-to-URL table plus any unresolved redirects. Generation alone does not verify a live destination.

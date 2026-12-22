---
name: campaign-audit
description: Diagnose paid media performance changes from ad exports and store totals across two periods.
---

# Campaign Audit

1. Record dates, time zone, channel, currency, attribution window, revenue definition and purchase event for both exports. Flag recent incomplete days, duplicated totals, or mismatched reporting windows before comparing.

2. Map each period to examples/ads.csv, keeping raw exports outside Git. Run `python3 hub.py run metrics PATH` separately for each. Check one campaign manually. Reconcile platform purchases against store orders without adding attributed orders across channels.

3. Break revenue into impressions × CTR × purchases per click × order value. Start with the largest absolute campaign revenue loss. Check tracking, spend and delivery before blaming the creative. Consult knowledge/measurement.md.

4. Return a before/after table, the largest measured driver, one alternative explanation and a reversible test with a decision metric. Leave budgets untouched.

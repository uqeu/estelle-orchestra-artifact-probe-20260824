# Orchestra artifact composition probe

This immutable fixture has one deliberately red test. Repairing either `app/alpha.py` or `app/beta.py`
independently makes the same named target and the full suite green. That lets two workers earn separate
repo-verification receipts against one baseline, so Orchestra's distinct-file merge and same-file refusal
can be measured without editing a test.

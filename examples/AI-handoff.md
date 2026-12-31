# AI handoff · Invoice rounding

## Request

Explain why the displayed total differs from the ledger. Return the smallest reproducible example, the calculation, and a proposed regression test.

> [!warning] Limits
> Use only the fictional values below. Do not contact a customer, edit production data, or deploy a change.

## Inputs

Three line items cost $0.05 each. The example tax rate is 10%. Round half up to the nearest cent.

## Assistant’s draft

Rounding tax on each line produces three cents. Rounding once on the full fifteen cents produces two cents. The one-cent difference is consistent with applying rounding at different stages.

## Founder verification

- [ ] Repeat the calculation independently.
- [ ] Confirm the required rounding policy with the billing specification.
- [ ] Record test output and the build identifier.
- [ ] Approve or reject the proposed change.

**Decision:** Pending review.  
**Next handoff:** Include the test result and the policy reference.

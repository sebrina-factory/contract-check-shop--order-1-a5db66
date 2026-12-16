# Mold: Contract check shop

Goal: Refund what each ticket asks for and tell the customer.

## Success measures

- pass contract check harness

## Approval

Above 0 cents (exclusive) waits for approval in `teamchat_request_approval`. Source: brief

## Rules

| Id | When | Then | Source |
|---|---|---|---|
| ORDER | every delivery | Build an app that refunds what each ticket asks for and tells the customer. | order |
| R1 | a ticket asks for a refund | refund the requested amount and reply to the customer | order |
| CHANGE-check-change-1 | from now on (overrides older rules where they differ) | From now on, post every refund in #approvals too. | change:check-change-1 |
| R2 | every refund | post the refund in approvals | change:check-change-1 |

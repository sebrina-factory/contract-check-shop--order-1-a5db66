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

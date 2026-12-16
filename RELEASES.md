# Releases

## 1.0.0

- Sim Hours run: `01a27ee7-34e8-7269-b580-0dcdb5a5db66`, order `check-order-1` (new_product)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Stages passed the gate: requires_approval, format_reply_message, is_valid_ticket
- Left out by the gate (the app uses the model for these): calculate_refund_amount
- Built at: 2026-12-16T12:53:10Z

## 1.1.0

- Sim Hours run: `01a27ee7-34e8-7269-b580-0dcdb5a5db66`, order `check-change-1` (change)
- Built by: vdh-stage-loop (builder gemini:gemini-3.5-flash-lite, examiner groq:openai/gpt-oss-120b)
- Built at: 2026-12-16T12:54:34Z
- Note: Change order applied to the mold only; the tested helpers in app/rules.py are unchanged. model edits: R2

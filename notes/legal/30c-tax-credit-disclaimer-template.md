# 30C EV Charger Tax Credit — Ad Disclaimer Template

> **Status**: Required overlay for any ad creative mentioning the federal 30C
> Alternative Fuel Vehicle Refueling Property Credit. Block all 30C ad creative
> from going live without this template applied. Apply via `lab/disclose.py`
> before upload — non-negotiable.

---

## 1. What the 30C credit is

Federal Section 30C credit (Alternative Fuel Vehicle Refueling Property
Credit). For residential property installed at a principal residence in an
eligible census tract.

- **Amount**: 30% of cost, capped at $1,000 per port (per refueling property item).
- **Eligibility**: Property must be placed in service in a census tract that is
  either (a) a low-income community per IRC §45D(e), or (b) NOT an urban area
  per the 2020 census. IRS Notice 2024-64 (Sept 2024) covers ~2/3 of US
  census tracts but EXCLUDES most large-metro urban tracts.
- **Cliff date**: Credit terminates for property placed in service after
  **June 30, 2026**, per One Big Beautiful Bill Act (signed July 2025).
  Originally scheduled to run through Dec 31, 2032.
- **Source**: IRS Notice 2024-64; OBBBA Section 70xxx (federal register).

---

## 2. What every 30C ad MUST include

### 2a. Hard-claim overlay (last 2 seconds of every video)

```
Federal 30C credit · up to $1,000 per port (30% of cost)
Eligible census tracts only · Credit terminates June 30, 2026
Not tax advice — consult a qualified tax professional
```

Style: white text, black 6px stroke, helvetica bold 36-48pt, position
center-bottom, 200px from bottom edge. Must remain on-screen for the final
2 seconds minimum.

### 2b. Eligibility-tract caveat (spoken or captioned during the hook)

If the hook says "Save $1,000 on EV charger installation" or similar, the
caveat must be either:
- spoken in the voiceover: "if your address is in an eligible census tract"
- OR captioned within the first 4 seconds: "Eligibility: qualifying tracts only"

Never imply universal eligibility. The IRS map shows ~33% of US census
tracts (mostly urban metros) are excluded.

### 2c. State license # (most states)

Per `electrical-license-overlay-checklist.md` — display the state license
number for the contractor running the ad in any state that requires it
(currently: TX, CA, FL, NY, NJ, MA, OH, GA, NC, VA, WA, AZ, NV, CO, IL).

### 2d. AIGC label (TikTok / Meta / YouTube Shorts)

If the video is Higgsfield-rendered or contains any AI-generated frames,
apply the platform's AIGC label at upload. Lab tooling: `lab/disclose.py`
auto-detects render provenance and applies.

### 2e. Brand misuse blocks

- **Generac**: do NOT show Generac branding without authorized-dealer
  agreement. The 30C credit applies to chargers, not generators, but lazy
  ad copy can imply otherwise.
- **Tesla**: do NOT show Tesla cars in install footage unless cleared with
  client. Default to generic plug-in.

---

## 3. What every 30C ad MUST NOT do

- Imply universal nationwide eligibility ("Every American qualifies").
- Use the word "guaranteed" anywhere near the dollar amount.
- Show a fictitious customer testimonial.
- State the credit as a federal "rebate" or "voucher" — it's a non-refundable
  tax credit. Wrong term = MARS flag risk on Meta.
- Mention pre-2026 credit amounts (the $7,500 number is the EV vehicle
  credit 30D, NOT 30C). Mixing the two is a frequent mistake.
- Claim the credit covers panel upgrade — it does not. Only the charger and
  associated property qualify.
- Run past June 30, 2026 without copy revision. Pivot to "ready for your
  next EV" / panel-upgrade angle.

---

## 4. Voiceover script blocks (drop into the hook beat)

### Compliant — works in any state

> "If your address qualifies, the federal 30C credit gives you up to $1,000
> back on EV charger installation. Eligibility ends June 30, 2026 — and
> qualifying takes thirty seconds. Free check below."

### Compliant — high-urgency variant

> "Three weeks left to claim up to $1,000 on EV charger installation. The
> federal 30C credit expires June 30, 2026, and not every address qualifies.
> Check yours in thirty seconds."

### Compliant — installer-POV / authority variant

> "I install EV chargers for a living. If your home is in a qualifying
> census tract, you can get up to $1,000 back from the federal 30C credit —
> but only until June 30, 2026. Here's how to check before you book."

### NON-compliant patterns (do not ship)

❌ "Every homeowner can claim $1,000 back" — overstates eligibility
❌ "Free $1,000 EV charger" — implies the credit covers installation 100%
❌ "Rebate ends soon" — wrong tax-instrument category
❌ "Stack with the $7,500 EV credit" — that's 30D not 30C; do not conflate

---

## 5. Suggested on-screen text overlays per beat

| Beat | Visual overlay |
|---|---|
| 1 (hook) | "$1,000 EV charger credit · ends June 30, 2026" |
| 2 (eligibility) | "Eligible: low-income or non-urban census tracts" |
| 3 (demo) | "30% of installation cost · capped at $1,000/port" |
| 4 (urgency) | "[N] days remaining — check your address" |
| 5 (CTA) | "Free 30C eligibility check + install quote ↓" |

---

## 6. Per-state line items

(Maintain this section as a living checklist. Verify in client onboarding.)

| State | License # required | NEC edition (2026) | Generator notes |
|---|---|---|---|
| TX | yes (TDLR ME-#) | 2023 | impact zone — pre-storm overlay |
| FL | yes (EC-#) | 2020 *(adoption pending)* | impact zone + engineer sign-off |
| CA | yes (C-10) | 2023 + Title 24 | EV charger panel-load calc mandatory |
| NY | yes (varies by NYC vs upstate) | 2023 | Clean Heat program separate from 30C |
| MA | yes (MEW-#) | 2023 | Mass Save rebate stacks on top |

(Expand per client; this is starter coverage only.)

---

## 7. Implementation checklist before any 30C ad ships

- [ ] Hard-claim overlay on final 2 seconds (Section 2a)
- [ ] Eligibility caveat within first 4 seconds (Section 2b)
- [ ] State license # overlay (Section 2c)
- [ ] AIGC label applied at upload (Section 2d)
- [ ] No prohibited claims (Section 3)
- [ ] Voiceover matches one of the compliant scripts (Section 4)
- [ ] Client signed off on per-state copy line items (Section 6)
- [ ] `lab/disclose.py --organic-pre-flight` passes
- [ ] Tax-professional disclaimer footer if landing page has any tax math
- [ ] Census-tract eligibility checker linked from landing page

---

## 8. Sunset plan (post-June 30, 2026)

Switch all `electrical-ev-charger-install.yaml` renders to the "ready for
your next EV" angle. The 30C urgency hook becomes false advertising after
June 30. Schedule a calendar block for **June 23, 2026** to:

1. Pause all 30C-mentioning ad creative.
2. Swap to panel-upgrade-as-EV-prep creative variants.
3. Update `prompts/ad-hooks/electrical-persona-bank.md` to remove 30C
   urgency language.
4. Archive expired creative to `gallery/_archived/30c-2026/`.

---

**Last verified**: 2026-05-10 against IRS Notice 2024-64 and OBBBA text.
Re-verify quarterly until sunset.

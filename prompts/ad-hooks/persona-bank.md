# Persona Bank — Buyer-Persona Hooks for Ad-Intent Renders

Andromeda (Meta's 2026 ad algorithm) rewards **buyer-persona variation** between ad variants — not text rewrites of the same hook for the same audience. The same product needs 3-7 distinct hooks, each landing for a different buyer mindset.

This bank complements [`prompts/hooks/archetype-bank.md`](../hooks/archetype-bank.md). The archetype bank is *psychological* (loss-aversion, curiosity, contrast). This bank is *segment-based* (price-sensitive vs status-driven vs convenience-led). Tag every ad-intent render with one of each.

## Why two banks

| Field | What it tags | Example |
|---|---|---|
| `hook_archetype` (psychological) | The mental lever | `loss-aversion` |
| `target_persona` (segment) | Who you're talking to | `price-sensitive` |

A `loss-aversion` hook for `price-sensitive` reads differently from a `loss-aversion` hook for `status-driven`. Both can be ★4+. Andromeda spreads winners across personas, so we need to deliberately produce that spread.

## The 7 universal personas

These work across most niches. Keep additional niche-specific personas in a per-niche addendum.

### A. price-sensitive

Mindset: "How much will it cost? Is this cheaper than what I'm doing now?"

Hook patterns:
- *"Stop paying $X/month for [common thing]. Here's how I cut it to $Y."*
- *"This costs less than [familiar reference] and lasts 3x longer."*
- *"Save $200 vs. [premium alternative] — same result."*
- *"After 6 months, this paid for itself by saving me [specific cost]."*
- *"[Niche pros] charge $X for this. I'll show you why $Y works just as well."*

### B. status-driven

Mindset: "What does this say about me? Will this make me look successful / discerning / ahead?"

Hook patterns:
- *"What [aspirational group] uses when they stop pretending."*
- *"The detail that separates a $30K kitchen from a $200K kitchen."*
- *"You can't fake this. People notice."*
- *"This is what high-end designers specify but never tell you about."*
- *"After installing this, every guest asks where I got it."*

### C. convenience-led

Mindset: "How fast? How easy? Can I do this without a contractor / specialist?"

Hook patterns:
- *"12-minute install. No tools beyond [common item]."*
- *"You don't need a contractor. Watch this."*
- *"While you wait for your coffee. Done."*
- *"Three steps, ten minutes, no measuring."*
- *"This is what I wish I'd known before hiring [contractor type]."*

### D. quality-obsessed

Mindset: "Is it durable? Will this fail in 2 years? What's it actually made of?"

Hook patterns:
- *"18 months of independent stress-testing. Here's what survived."*
- *"This is the only [thing] that didn't fail under [extreme condition]."*
- *"Why my grandfather's [item] still works and yours won't."*
- *"The material spec [premium brand] doesn't want you to compare."*
- *"After 47 of these in real homes, here's what breaks first (and what doesn't)."*

### E. novelty-seeker

Mindset: "Is this new? Have I seen this before? Is this a thing now?"

Hook patterns:
- *"This goes right [unexpected place] — so cool."*
- *"I've never seen anyone do this. But it works."*
- *"The first [niche] product that [unexpected feature]."*
- *"Wait until you see frame 4."*
- *"This shouldn't work. Watch."*

### F. validation-seeker

Mindset: "Are other people doing this? What do experts say? Will I look stupid?"

Hook patterns:
- *"2,847 [pros / homeowners / parents] are switching to this. Here's why."*
- *"I asked 50 [authorities] their best advice. They all said this."*
- *"My [authority figure] makes me do this every time."*
- *"After 47 [cases], I never use the brand most people recommend."*
- *"3 out of 5 [specialists] in our shop use this for their own homes."*

### G. risk-averse

Mindset: "What if this doesn't work? What's the downside? What's my exit?"

Hook patterns:
- *"Money-back if it doesn't [specific result] in 30 days."*
- *"You can return it after using it for a month — they let me."*
- *"If this fails, [specific cheap fallback]. Worst case scenario."*
- *"I tested this for 6 months before recommending it to my mother."*
- *"The fine print [premium brand] doesn't want you to read — and why this is the safer bet."*

## How to use

For ANY ad campaign, generate **at least 3 of these personas** as parallel hooks for the same product:

```bash
# 1. Render the product-demo or PAS framework once with the canonical hook
./venv/bin/python projects/viral-video-creation/lab/render.py \
  --prompt "..." --notes "target_persona=price-sensitive"

# 2. Use lab/promote.py --layer 2 to generate per-persona variants
#    The Layer-2 system prompt already varies "psychological lever";
#    pass --niche to bias toward your audience type.
```

Tag every ad-intent render with `target_persona`. `learn.py` aggregates by persona once you have 10+ rated ads — surface which persona converts best PER niche.

## Cross-tab with archetype

Every persona × archetype combination is a discrete creative slot. 7 personas × 5 archetypes = 35 cells. You don't need all 35 — but for any campaign:

| Step | What |
|---|---|
| 1 | Pick the niche (cabinet-maker / HVAC / etc.) |
| 2 | Pick 3 personas (default trio: price-sensitive + status-driven + risk-averse) |
| 3 | Pick 2 archetypes (default: loss-aversion + curiosity-gap) |
| 4 | Render 3×2 = 6 variants. Score each. |
| 5 | Pick the top 2. Re-render at HIGH quality (cost is flat per `4f38af9a`). |
| 6 | Run as ad. |

After 3-4 niches × 6 variants = 18-24 ad renders, `learn.py` will surface the persona × archetype combinations that compound. That's the persona-aware moat the parallel agent's research identified.

## Anti-patterns

- **Don't use one persona for an entire campaign.** Andromeda penalizes audience monoculture. Always 3+.
- **Don't conflate persona with niche.** "Cabinet maker" is a niche. "Status-driven cabinet customer" is a persona. They're orthogonal axes.
- **Don't ignore overlap.** A single hook can target 2 personas (e.g. price-sensitive + risk-averse: "money-back, half the price"). Tag the primary, mention the secondary in `notes`.
- **Don't hand-write text into the prompt.** Hook caption text is a separate layer (ffmpeg drawtext). The Higgsfield prompt is purely visual.

## Sources

- Meta Andromeda persona-spread requirement (Hustler Marketing 2026, AdAmigo)
- Foreplay's persona-prompt taxonomy (commercial inspiration; not copied)
- Direct-response copywriting canon (PAS, AIDA, FAB)
- Niche persona research on cabinet/HVAC/legal/dental from research-best-of-2026.md

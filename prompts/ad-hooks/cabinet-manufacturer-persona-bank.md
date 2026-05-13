# Cabinet Manufacturer — Persona-Segmented Hook Bank — 2026 (B2B)

> Cabinet manufacturers do not sell to homeowners. They sell to dealers, builders, designers, and small custom shops who in turn put product into end-customer kitchens. Marketing channels are LinkedIn paid social, trade publications, KBIS / IBS / AWFS booth presence, dealer-rep direct outreach, and email — with TikTok serving as a brand/craft layer (factory tour, finish demos) rather than a B2B lead engine. Sales cycles run 6-18 months for dealer recruitment, 2-8 weeks for builder project specs. KCMA tracks ~300 member manufacturers and the U.S. cabinet market is projected to exceed $34B by 2026, but reported sales were down 9.1% YoY in February 2026 — meaning dealer-recruitment ads sit in a defensive, share-of-wallet environment, not an expansion one. Use with `lab/batch.py --hooks-file prompts/ad-hooks/cabinet-manufacturer-persona-bank.md`.

---

## Buyer-journey timeline (B2B — by persona)

| Persona | Trigger -> first contact | Sample / discovery phase | Spec / quote phase | First PO | Total cycle |
|---|---|---|---|---|---|
| 1 — Dealer | Week 0-2 (rep call, KBIS booth, LinkedIn form) | Week 2-12 (samples, plant visit, ERP catalog import) | Week 12-26 (display contract, designer training) | Month 6-12 | 6-18 months |
| 2 — Builder / GC | Week 0-1 (urgent — schedule slip) | Week 1-3 (full set sample to job trailer) | Week 2-6 (community spec sheet, pricing lock) | Week 4-8 | 2-8 weeks |
| 3 — Designer | Week 0-1 (trade-program application) | Week 1-2 (sample-day, finish kit) | Week 2-3 (first client spec drawn in catalog) | Week 2-4 | 1-3 weeks (then recurring 8-15 kitchens/yr) |
| 4 — Custom shop | Week 0-1 (sample-pack order $X) | Week 1-2 (finish test on shop floor) | Week 2-4 (first contract spec) | Week 2-4 | 1-4 weeks |
| 5 — Marketing manager | Week 0-1 (asset-library request) | Week 1 (branded creative download) | Week 1-2 (first ad deployed) | n/a — co-op recoup quarterly | 1-2 weeks |

Decision authority varies: dealer = principal owner; builder = VP construction or director of purchasing; designer = solo principal; shop = owner; marketing manager = dealer-employee + dealer-principal approval. Hook copy must match the title in the targeting filter.

---

## Persona 1: Independent Kitchen Dealer (signing on a new line, 6-18mo cycle)

**Trigger**: Current line raised wholesale 8%+ at MAP, lead times slipped past 6 weeks, a flagship door style was discontinued, or the rep stopped returning calls. Margin pressure forces the dealer to evaluate alternatives.
**JTBD**: Add (or replace) a manufacturer line that protects gross margin, ships on time, and gives the dealer something the competing showroom across town does not carry.
**Block**: Switching cost is high — display kits, designer training, ERP catalog import, and 90-day pricing rewrite all happen before the first PO. Dealer wants proof of fill rate, not glossy renderings.
**Decision lag**: 6-18 months from first rep call to signed dealer agreement. KBIS booth visit is typically week 1, samples ship week 4, first quote-on-spec in week 12, display showroom contract month 6.
**Best framework**: Proposed `cabinet-mfr-dealer-recruit.yaml` (see Cross-references) — built around fill-rate proof + territory protection + co-op marketing dollars.
**Best channel**: LinkedIn Lead Gen Forms targeting "Owner / GM / Showroom Manager" at kitchen-and-bath dealerships ($50-150 CPL per AeroLeads / The B2B House 2026 benchmarks). KBIS booth + AWFS Fair (next: July 13-15, 2027) for in-person closes. Trade-publication direct response in *Kitchen & Bath Design News* and *Woodworking Network* for credibility frame.

**Hooks**:

1. Your current manufacturer just bumped wholesale 8% and pushed lead time to seven weeks — we ship assembled stock in 5 to 7 business days and we hold pricing for the calendar year.
2. We are signing one new dealer per metro this quarter — if your zip code is still open you get exclusive territory protection on the Access line and a $4,800 display credit on your first PO.
3. Most cabinet reps walk a deck. Our regional rep walks your showroom floor, audits your top ten SKUs against ours, and shows you the margin delta line by line — book the 45-minute audit.
4. We replaced a dealer's discontinued door style in 14 days with a sliding-dovetail equivalent at the same price point — that is the difference between losing the kitchen and keeping it.
5. Co-op marketing budget on this line is 3% of net purchases, paid quarterly, no preapproval ceremony — your Meta ads, your Google Local Service Ads, your showroom event spend, all reimbursable.

---

## Persona 2: Production Builder / Multifamily GC (volume, lead-time-driven)

**Trigger**: Standing manufacturer missed a deliver-to-site date on a 40-unit phase, super is now staging drywall around empty cabinet runs, or pricing on the next phase came in $180/unit over the bid sheet. Builder cannot tolerate the schedule slip a second time.
**JTBD**: Source a manufacturer who hits committed deliver-to-site dates on multi-phase projects, protects unit pricing across a 12-month build, and ships full sets (no partial PO chaos).
**Block**: Switching mid-community is contractually messy; spec sheet must be reissued; designer of record has to re-approve. Builder needs lead-time guarantee in writing and a pre-construction pricing lock.
**Decision lag**: 2-8 weeks from initial sample shipment to first PO on a new community. Faster than dealer cycle because the pain is immediate (job site is bleeding) and decision authority sits with one VP of construction.
**Best framework**: Proposed `cabinet-mfr-builder-leadtime.yaml` — built around delivery-date guarantee + pricing lock + full-set ship policy. See Cross-references.
**Best channel**: LinkedIn paid social to "VP Construction / Director of Purchasing / Senior Project Manager" at top-200 builders by NAHB ranking ($60-110 CPL). NAHB IBS booth (Orlando Feb 17-19, 2026 co-located with KBIS). Targeted email-list rentals from *Builder* and *Professional Builder*.

**Hooks**:

1. We guarantee deliver-to-site dates in writing on multifamily PO over 24 units — miss the date and we credit 2% per business day. Read the contract before your next bid sheet goes out.
2. Production builder lost three days to a cabinet delivery slip on a 60-unit phase — they switched to us on phase two, hit every date, and locked unit pricing for the remaining 480 doors.
3. We ship full kitchen sets to the unit address, not pallets to the central warehouse — your super installs from the box, your trade partners stop chasing parts.
4. Bid sheet pricing locked for 12 months on multifamily PO over 100 units — no quarterly steel-surcharge surprises, no escalator clauses, no "current market conditions" letters.
5. Send us your next community's spec sheet by Friday and we will return a per-unit quote, ship date, and inventory hold confirmation by Tuesday — most reps take three weeks.

---

## Persona 3: Independent Designer (recommending to homeowner client)

**Trigger**: Client picked an aspirational door style from Houzz that the designer's existing manufacturer cannot match, or the designer is opening her own studio and needs to enroll in trade programs that pay her instead of routing through a dealer.
**JTBD**: Find a manufacturer trade program that pays the designer directly (commission or trade discount), supplies on-demand renderings and finish samples, and treats the designer as the client (not the homeowner).
**Block**: Most designers have been burned by manufacturers who skip the designer once the homeowner is identified. Approval friction (Homemakers-style 5-business-day review) feels insulting. Designers want to be admitted, not vetted.
**Decision lag**: 1-3 weeks from program application to first spec. Once enrolled, the designer becomes a recurring channel — average 8-15 kitchens per year per active designer.
**Best framework**: `proof-stack.yaml` (existing — testimonial + designer-portfolio social proof). Pair with proposed `cabinet-mfr-designer-trade.yaml` (commission structure + sample-day + designer-day events).
**Best channel**: LinkedIn Lead Gen Forms targeting "Interior Designer / Kitchen Designer / Owner" with ASID or NKBA in profile ($35-80 CPL — lower-end of building products range because IC seniority). *Interior Design* magazine sponsored content. NKBA local-chapter event sponsorships.

**Hooks**:

1. Our designer trade program pays 12% commission on every kitchen you spec — direct deposit, not routed through a dealer, not held against a future order.
2. Designer-day at our Lancaster facility — bring three clients, get three quotes returned same-day, finish samples in your hand before you leave. Next session opens registration Friday.
3. Approval into our trade program takes 48 hours, not five business days — send your portfolio link, get a designer ID, start specifying Monday.
4. 3D renderings turned around in 24 hours for trade-program designers, branded with your studio name, not ours — your client never knows which manufacturer drew the kitchen.
5. The last manufacturer routed your client around you. We give you a private dealer portal, your client cannot order without your designer ID — your commission is locked the day the spec hits our queue.

---

## Persona 4: Small Custom Cabinet Shop (sourcing components, doors, or boxes for millwork partnerships)

**Trigger**: In-house finish booth is the bottleneck, painted-door lead time is 17-19 business days (per CabinetNow 2026), or a contract job requires a door style the shop cannot mill profitably under $X per opening.
**JTBD**: Outsource doors, drawer fronts, or assembled boxes to a wholesale component supplier so the shop can take more contracts without expanding the finish line.
**Block**: Shop owner is protective of margin and quality reputation — will not put a third-party door on a custom job unless the supplier's finish matches the shop's standard.
**Decision lag**: 1-4 weeks. Single decision-maker (owner). Decision is gated on first sample finish quality, not on price.
**Best framework**: `cost-breakdown.yaml` (existing — transparent unit-economics math) + proposed `cabinet-mfr-shop-component.yaml` (component-supplier-to-shop B2B).
**Best channel**: *FDMC* + *Woodworking Network* sponsored content + AWFS Fair booth (next: July 13-15, 2027). LinkedIn ($50-100 CPL) targeting "Owner / Production Manager" at shops under 25 employees. Cabinet Makers Association direct mail.

**Hooks**:

1. Painted doors finished in our spray booth ship in 10 business days at $X per square foot — your finish booth stops being the bottleneck on your next contract.
2. Sliding-dovetail box construction, ready-to-assemble in 15 minutes by your install crew — same hardwood, same glue line, half the labor hours per box.
3. Order ten doors as a sample pack for $X, test the finish on your shop floor, decide before you commit to a contract — no minimum order, no rep call.
4. Custom width, depth, height modifications priced at standard — your shop quotes the spec without absorbing a custom-size surcharge.
5. We ship to your shop, you mark up, you install — your customer never sees our box, your warranty, your relationship, your invoice.

---

## Persona 5: Showroom Marketing Manager (running their own dealer's ad campaigns)

**Trigger**: Dealer principal cut marketing budget 20% mid-year, the manufacturer's co-op portal is broken or paperwork-heavy, or a competing showroom across town just launched a "free 3D design" campaign and is winning the next-90-day leads.
**JTBD**: Get manufacturer-funded creative assets, co-op dollars, and pre-built ad creative the marketing manager can deploy on Meta and Google this week — not next quarter.
**Block**: Most manufacturer co-op programs require pre-approval forms, brand-team sign-off, and 60-day reimbursement windows. Marketing manager wants ready-to-run creative, not a brand-guidelines PDF.
**Decision lag**: 1-2 weeks. Marketing manager evaluates manufacturers on speed-to-asset more than on product quality (product is the dealer's choice; assets are hers).
**Best framework**: `proof-stack.yaml` (existing — co-op-success-story testimonials) + proposed `cabinet-mfr-coop-creative.yaml` (asset-library + 3% co-op + branded-tools playbook).
**Best channel**: LinkedIn targeting "Marketing Manager / Marketing Director" at kitchen-and-bath dealerships ($40-90 CPL). KBIS marketing-track sessions. NKBA chapter marketing-committee sponsorships.

**Hooks**:

1. Co-op dollars on our line are paid quarterly at 3% of net purchases — no preapproval, no brand-team queue, you spend it, you submit the receipt, we wire it.
2. Branded Meta ad creative for every door style in our catalog — your showroom name in the corner, our SKU in the spec, ready to run by Wednesday.
3. The "free 3D design" landing page your competitor is using? We built ours first, your showroom can deploy it co-branded today, three-page funnel, lead form on every page.
4. Designer-day events at your showroom, fully underwritten by our co-op — we ship the samples, we send the rep, you keep the leads. Next available date is two weeks out.
5. Comparison guide template, specification calculator, video explainer library — all branded white-label to your showroom, your designer ID watermark, your phone number on the CTA.

---

## Verified creators / agencies to swipe

| Handle / Agency | Followers / Specialty | Source |
|---|---|---|
| **No verified cabinet-manufacturer TikTok creator >50K confirmed** | — | Searches across Modash, Favikon, Feedspot, ServiceTitan, and direct TikTok discovery on "cabinet manufacturer," "Cabinet Joint," "KraftMaid," "Wellborn" surface no manufacturer-operated account at scale. Wellborn appears in TikTok creator partnership content (e.g., @dustyslay sponsored kitchen post) but does not run a high-follower brand handle itself. KraftMaid is tagged in homeowner-generated content but has no verified high-follower brand presence. Apply handle-verification-2026-05-10.md provenance rules: do NOT cite a manufacturer TikTok account by handle without direct profile verification. |
| @johnmalecki | 1M+ across platforms / former NFL builder, woodworking + maker | Favikon Top 20 Woodworking 2025. Swipe: builder-bunker membership model = analog for dealer-loyalty programs |
| @mattcremona | Mid-tier (50K+) / Twin Cities woodworking, sawmill + furniture | Modash Top 20 American Woodworking 2026. Swipe: craft + process B-roll, finish-coat detail shots |
| @jimmydiresta | Macro / 50+ years tools, multi-disciplinary maker | Favikon. Swipe: factory-floor authenticity, no polish needed |
| **Kitchen & Bath Design News** | Trade publication, ~30K LinkedIn followers | kitchenbathdesign.com — sponsored-content swipe source for Persona 1 + 3 |
| **Woodworking Network / FDMC** | Trade publication for shops | woodworkingnetwork.com — Persona 4 swipe source |
| **Kitchen365** | B2B platform, 600+ cabinet manufacturer customers, processes $1B+ annual transactions | kitchen365.com — Persona 5 partner-tool swipe source |
| **Milia Marketing** | Agency that ran Choice Cabinet B2B + consumer Google + Facebook | miliamarketing.com case study — Persona 1 + 5 agency benchmark |

**Provenance note**: The B2B cabinet-manufacturer TikTok creator landscape is materially absent at >50K verified follower threshold as of 2026-05-10. Recommended substitution: swipe style from woodworking generalists (Malecki, Cremona, DiResta) for craft B-roll, and from B2B trade publications (KBDN, FDMC, Woodworking Network) for authority framing. Do NOT invent manufacturer handles. Re-verify quarterly — the gap is itself a market opportunity for an early-mover manufacturer to build a 100K+ account.

---

## Cross-references to framework YAMLs

| Persona | Existing framework that transfers | Proposed new framework (does not exist yet) |
|---|---|---|
| 1 — Independent Kitchen Dealer | `proof-stack.yaml` (dealer-success testimonials) | `cabinet-mfr-dealer-recruit.yaml` — fill-rate proof + territory + co-op pitch, 5 beats, 30s |
| 2 — Production Builder / GC | `cost-breakdown.yaml` (pricing lock math) | `cabinet-mfr-builder-leadtime.yaml` — deliver-to-site guarantee, 5 beats, 25s |
| 3 — Independent Designer | `proof-stack.yaml` (portfolio + commission) | `cabinet-mfr-designer-trade.yaml` — 12% commission + designer-day, 5 beats, 22s |
| 4 — Small Custom Cabinet Shop | `cost-breakdown.yaml` (component unit economics) | `cabinet-mfr-shop-component.yaml` — outsourced doors + boxes, 5 beats, 22s |
| 5 — Showroom Marketing Manager | `proof-stack.yaml` (co-op-success testimonials) | `cabinet-mfr-coop-creative.yaml` — asset library + co-op dollars, 5 beats, 20s |

**B2B framework gap**: Existing framework library was built for B2C kitchen remodeling (`kitchen-before-after-reveal`, `kitchen-financing-explainer`, `kitchen-aging-in-place`). None of those transfer cleanly to a dealer / builder / designer / shop audience because the buyer is not the end-user, decision lag is 5x-20x longer, and the offer is a wholesale relationship not a retail transaction. The five proposed YAMLs above should be drafted as a B2B framework subdirectory (`frameworks/b2b-cabinet-mfr/`) with shared beat structure but B2B-native language (PO, MAP, lead time, co-op, dealer agreement, territory) instead of homeowner-native language (consultation, financing, dream kitchen, free quote). Spec this as a sequenced add to `notes/frameworks-roadmap-b2b.md`.

---

## Compliance overlay (B2B-specific)

**FTC sponsored-content disclosure**: Trade publication sponsored content (KBDN, FDMC, *Builder*) must carry "Sponsored" or "Paid content" labels in title and on landing page per FTC 16 CFR Part 255 Endorsement Guides. Native-look executions without the label trigger trade-publication editorial pushback and FTC inquiry risk. Verify each placement before signing the insertion order.

**LinkedIn paid social policy**: LinkedIn prohibits ads targeting users based on protected categories (age, gender, race) and restricts ads referencing union activity, employment opportunities by inference, or competitor brand names. Dealer-recruitment hooks naming a competing manufacturer ("Your current XYZ rep just raised wholesale 8%") risk rejection — use category language ("Your current manufacturer just bumped wholesale 8%") instead.

**KCMA / ESP / CARB certification claim accuracy**: KCMA A161.1 performance standard, ESP (Environmental Stewardship Program) seal, and CARB Phase 2 formaldehyde compliance are auditable certifications. Claim them only if the manufacturer is a current KCMA member with an active seal — KCMA membership lapsed by American Woodmark, MasterBrand, and Cabinetworks Group in October 2022, and ads citing legacy KCMA-member status for those brands are false. Verify membership at kcma.org/membership before publishing. Over 60+ manufacturers currently hold the ESP seal per KCMA's 2026 reporting.

**Trade-show contract restrictions on competitive comparisons**: KBIS and IBS exhibitor agreements prohibit on-floor signage or AV that names competing exhibitor brands. Pre-show and post-show digital ads have no such restriction, but on-floor booth creative must use category language only. Read your exhibitor agreement Section 7 before printing booth graphics.

**Trademark blocks (no logos without dealer / MAP agreement)**: KraftMaid, Diamond, Merillat (all MasterBrand), Wood-Mode, Wellborn, Showplace, Conestoga, Plain & Fancy — these names and logos are protected trademarks. Do not display logos, finish-line photos with visible brand stamps, or competitor doors in side-by-side comparisons without a signed dealer agreement and MAP compliance. Comparative advertising is legally permitted under Lanham Act if claims are truthful and substantiated, but trade-show contracts and dealer agreements often override that with stricter clauses.

**AIGC labeling**: TikTok auto-labels via C2PA, Meta MARS reviews ad creative + landing page. AI-generated factory-tour B-roll, AI-generated showroom renderings, and AI-voiced testimonials must carry visible disclosure per `lab/disclose.py` before upload. Trade-publication sponsored content has the same requirement under FTC AI guidance updated December 2025.

**No fabricated lead-time claims**: Lead-time claims are auditable by the buyer on first PO. A hook claiming "5-7 business days" must match the dealer-agreement attachment. CabinetNow's 2026 published lead times — Stock Cabinets 5-7 days, Painted/Primed 17-19 days, RTF 10-12 days, Modern RTF 12-14 days — are the industry's transparency benchmark. Fabricated lead times trigger contract disputes and lost-PO reversals, and false-advertising claims under FTC 5(a) carry $50K+ civil penalties per violation.

**Last verified**: 2026-05-10. Re-verify KCMA member roster (kcma.org) and competitor lead times quarterly. Re-verify KBIS/IBS exhibitor contract restrictions annually at registration.

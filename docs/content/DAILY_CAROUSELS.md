# Daily Instagram carousels (@tilksweb) — runbook

Owner instruction (2026-12-15): check X (Twitter) every day; at least 2 carousels per day.
Method: the Albert news-carousel transcript (see docs/LEARNING_LIBRARY.md) — no Poppy.
Never publish without the owner's explicit "yes" for that post.

## Steps (one run per morning)
1. **Research X** in the owner's signed-in built-in browser (remote-devices Claude_Browser tools).
   - Search the last 24 h, e.g. `(claude OR anthropic OR openai OR chatgpt OR gemini OR "ai agent") min_faves:500 since:YYYY-MM-DD`,
     plus official accounts: @claudeai @AnthropicAI @OpenAI @GoogleDeepMind.
   - X blocks eval: inline any harvest JS per call.
   - Skip topics already posted (see "Posted" list in docs/PROJECT_STATUS.md and drafts in vidIQ).
2. **Pick the 2 best** (new + useful + visual + verifiable). Verify every fact from the original post or a news source.
   Only facts from sources; no invented claims, no offers/CTAs the owner did not state.
3. **Hook** = brand name big first, then one concrete change (vidIQ outlier finding). No clickbait.
4. **Images**: the post's own image (pbs.twimg.com is allowlisted), credited on the slide ("Image: @account on X").
   Keep downloaded images in /tmp, never in this public repo.
5. **Build** with `tools/carousel/carousel.py` (6–7 slides: cover → 3–4 text/list → end "Save this for later").
   Look at a contact sheet of the JPEGs before uploading (QC: legible, no overflow, correct facts).
6. **Upload** each JPEG with `vidiq_upload_image` (no image → uploadUrl+transferId; `curl -X PUT --data-binary @file`; call again with transferId). Max 5 open links at once.
7. **Draft** with `vidiq_social_post_draft_create`, Instagram accountId `30107495295521590`, caption:
   hook line, 2–3 short lines, "Save this for later.", "Source: …", 5 hashtags. Planned times 12:00 and 19:00 Europe/Berlin.
8. **Ask the owner** (SendUserMessage, Latvian, short): show the 2 covers + captions + times and ask for "jā".
   Publish (`vidiq_social_post_publish`) only after his yes for those exact drafts.
9. Note the topics in docs/PROJECT_STATUS.md (Posted list) and commit.

## Limits
- X research needs the owner's computer awake with the Claude desktop app open. If unreachable: say so, do not invent topics.
- Keep it economical (owner's Claude usage): no extra renders, one QC sheet per carousel.

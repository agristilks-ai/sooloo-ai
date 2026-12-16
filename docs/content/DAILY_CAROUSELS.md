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
1b. **Check GitHub Trending** (owner decision 2026-12-16): https://github.com/trending (daily + weekly), also Show HN and r/selfhosted when time allows.
   Look for free/open-source tools that replace something people pay for.
2. **Pick the 2 best**: one news topic from X + one "free tool vs the paid thing" topic from GitHub when a good one exists (new + useful + visual + verifiable). Verify every fact from the original post or a news source.
   Only facts from sources; no invented claims, no offers/CTAs the owner did not state.
3. **Hook** = brand name big first, then one concrete change (vidIQ outlier finding). No clickbait.
4. **Images**: the post's own image (pbs.twimg.com is allowlisted), credited on the slide ("Image: @account on X").
   Keep downloaded images in /tmp, never in this public repo.
5. **Build** with `tools/carousel/carousel.py` (6–7 slides: cover → middle → end "Save this for later").
   **Show the real thing (owner feedback 2026-12-15):** every carousel must use at least 3 different slide types, and at least 2 slides with real visuals:
   - `browser()` / `phone()`: a real screenshot of the product (from the official post, or taken in the built-in browser from the official page);
   - `prompt()`: the exact prompt from the source, in a chat box;
   - `compare()`: before vs now; `stat()`: one big verified number.
   Text-only `text()`/`lst()` slides: at most 2 per carousel. Never repeat the same layout on consecutive slides.
   Company logos: never draw or recreate them; only show them as they appear inside the company's own published images.
   Look at a contact sheet of the JPEGs before uploading (QC: legible, no overflow, correct facts).
6. **Upload** each JPEG with `vidiq_upload_image` (no image → uploadUrl+transferId; `curl -X PUT --data-binary @file`; call again with transferId). Max 5 open links at once.
7. **Draft** with `vidiq_social_post_draft_create`, Instagram accountId `30107495295521590`, caption:
   hook line, 2–3 short lines, "Save this for later.", "Source: …", 5 hashtags. Planned times 12:00 and 19:00 Europe/Berlin.
8. **Ask the owner** (SendUserMessage, Latvian, short): show the 2 covers + captions + times and ask for "jā".
   Publish (`vidiq_social_post_publish`) only after his yes for those exact drafts.
9. Note the topics in docs/PROJECT_STATUS.md (Posted list) and commit.

## "Free tool vs paid" format (reference: @theopenstack carousel, 1,022 shares)
- One tool per slide: headline "The $X <thing>." (the paid thing it replaces, price verified on the official pricing page), category chip, 1–2 line plain explanation, real README/GitHub screenshot in a frame, GitHub stars chip, repo path.
- Verify before posting: licence, truly free (no paid API hidden behind it, e.g. "Powered by" a paid service), last update, star count on the day.
- Never invent or round up prices; if the comparison is a stretch, say "alternative to" instead of a $ figure.
- Never recommend installing code we have not checked; describe it, don't tell people it is safe.

## Limits
- X research needs the owner's computer awake with the Claude desktop app open. If unreachable: say so, do not invent topics.
- Keep it economical (owner's Claude usage): no extra renders, one QC sheet per carousel.

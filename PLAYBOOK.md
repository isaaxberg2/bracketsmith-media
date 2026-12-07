# Bracketsmith Social Playbook

Read this at the start of every weekly social run. It is the single source of truth for posting.

## Brand
- Name: **Bracketsmith** (do not rename). Handles: @bracketsmithco on Instagram, Pinterest and X.
- Owner: Isaac. He approves a **weekly batch**. He does not want to film, edit or design anything.
- Tone: upbeat, helpful, plain English. No jokes at anyone's expense, no negativity.
- Never use the owner's dad's work tools or connectors (Gmail, Google Drive/Docs/Sheets, Notion, Basecamp, Boom, Buckeye Ops, Meetings, Claude Data). Bracketsmith uses only PostZen, this GitHub repo, and the web.

## Shop
- Etsy shop: https://www.etsy.com/shop/BracketsmithCo
- Products (all $7.99 digital downloads):
  - Football Squares Pool Manager (Google Sheets + Excel): https://www.etsy.com/listing/4631676113
  - Fantasy Football Season Awards Kit (fillable PDF): https://www.etsy.com/listing/4631669618 (also on Gumroad)
  - New Year's Eve Party Games 2027, printable PDF, $5.99 (Party Games section, live Dec 5):
    - Midnight Gold (navy and gold): https://www.etsy.com/listing/4633155941
    - Black and Gold: https://www.etsy.com/listing/4633162328
    - Pink Champagne (pink and gold): https://www.etsy.com/listing/4633162768
    - Images for posts: run the PDFs' pages through a mockup script; party pins go on the NYE board. **Top posting priority until Dec 30.**
- Built, waiting to be listed: Bowl Pick'em Pool 2026-27 (Google Sheets/Excel, $7.99) with Selection Day matchups, sent to Isaac Dec 6. First bowl game Sat Dec 12; post it hard Dec 7-12 once its listing link is added here.
- Strategy (Dec 5, 2026): Bracketsmith is a BROAD template and printables shop, not just sports. Isaac asked to expand much broader and build volume. Same product in several color themes = separate listings. Target ~35-40 listings by end of January, 100+ by summer.
- Lanes: (1) money spreadsheets (budgets, debt payoff, savings), (2) planners and trackers (habit, goals, meal, fitness), (3) party game printables (holidays, baby/bridal shower, bachelorette, birthdays), (4) wedding planning, (5) small business tools, (6) sports pools and fantasy (seasonal), (7) students/teachers.
- Launch order: Budget bundle (by Dec 15) -> Habit tracker + goal planner (Dec 18) -> NFL Playoff Pool (Dec 22) -> meal planner, fitness tracker, savings challenges, Valentine's/Galentine's games, Big Game party bundle, wedding planner, baby shower games, small business tracker (January) -> March Madness, bridal shower, bachelorette, St. Patrick's games (February).
- Shop sections: Football Pools, Fantasy Football, Party Games, Budgets & Money, Planners & Trackers (add more as lanes launch). Add a Pinterest board for each lane when its first product lists.
- On Etsy listings say "Big Game", not "Super Bowl" (trademark). Hashtags and Pinterest keywords may use "Super Bowl" as a search term.

## PostZen (connector: PostZen)
- Profile id: `m5721rythzcbqegvsb2hjg87w58kg7c3`
- Instagram account id: `j976p98s6kptvsf1d1fe32rmkn8kh2c5`
- Pinterest account id: `j971n93akkgp8pq4jkqkhjxwn98kh77y`
- Pinterest boards:
  - Super Bowl Squares & Football Party Ideas: `227854131086813303`
  - Fantasy Football League Ideas & Awards: `227854131086813304`
  - New Years Eve Party Games & Ideas: `227854131086818371`
- **Free plan: 20 published posts per calendar month** (drafts don't count). Call `getUsage` before every batch and never schedule past the limit.
- Default weekly batch on the free plan: **2 Pinterest pins + 2 Instagram posts**. If the plan is upgraded (unlimited), move to 1 pin per day + 3-4 Instagram posts.

## Images
- Make images with `scripts/make_pin.py` (Python + Pillow, fonts: Inter and Anton) or a new script in `scripts/`.
- Sizes: Pinterest 1000x1500, Instagram feed 1080x1350.
- Commit images to `pins/` and push to `main`. Use the raw URL in PostZen:
  `https://raw.githubusercontent.com/isaaxberg2/bracketsmith-media/main/pins/<file>.png`
- Look at every image before using it (no overlapping or cut-off text).
- Colors: navy #0E1B2E, gold #F2B33D, green #1F7A4D, white.

## Post rules
- Pinterest: keyword-rich title (under 100 chars), 2-3 sentence keyword description, `link` = the Etsy listing URL, alt text, the right board. Best times: evenings ET (8-9:30 PM) and weekends.
- Instagram: hook in the first line, short benefit list, "Link in bio", max 5 hashtags. Best times: 11 AM-1 PM ET.
- Vary hooks and angles each week (pain point, how it works, party tip, deadline countdown, social proof once reviews exist).
- Rotate posts across ALL lanes, not just sports. Seasonal priority: Dec = fantasy playoffs/awards + squares early; Jan-early Feb = squares (Big Game is the peak) + budget templates; Feb-Mar = March Madness.

## Weekly flow
1. Check usage and what's already scheduled (`listPosts`).
2. Build the week's images + captions and create them as **drafts** in PostZen.
3. Send Isaac one message listing the drafts (day/time, platform, caption) and ask for approval.
4. When he approves, convert each draft to scheduled with `updatePost` + `scheduledFor` (timezone America/New_York). If he asks for changes, make them first.
5. Log the week below.

## Log
- 2026-12-05: Isaac chose to stay on the PostZen free plan for now (Option A). Facebook = Instagram's automatic share to the Bracketsmith Facebook Page (being tested; not verified for API-scheduled posts). TikTok waits until a paid upgrade (unlimited posts, $3 per extra account), suggested by early January before the Big Game rush; that decision is Isaac's.
- 2026-12-05: Created both Pinterest boards. Scheduled IG post 01 (Sat 11:30 AM) and pin 01 (Sat 8:30 PM). 2 of 20 December posts used.
- 2026-12-05: Isaac set up his Instagram profile. Strategy changed to a broad multi-niche catalog (see Shop). Built the NYE Party Games bundle (3 themes).
- 2026-12-05: 3 NYE listings published. Created the NYE Pinterest board.
- 2026-12-06: Week of Dec 7-13 approved and scheduled (images: `scripts/make_week_2026_12_07.py`). Tue 8:30 PM pin NYE Midnight Gold (hook: "party going to midnight"); Wed 12 PM IG NYE Black and Gold ("Beat the 11 PM lull"); Fri 12 PM IG Fantasy Awards Kit ("Crown your league champ"); Sat 8:30 PM pin NYE Pink Champagne (girls' night / bachelorette keywords). 6 of 20 December posts used once these publish; 14 left for Dec 14-31. Flagged to Isaac: NYE trivia Q5 answer key says "D) 12" but the question has only options A-C. Etsy shop page couldn't be fetched this run (permission prompt unanswered), so new listings weren't checked. Fantasy image is an illustrated certificate (no product images in the repo).
- 2026-12-06: Bowl Pick'em finished with real matchups and sent to Isaac to list.

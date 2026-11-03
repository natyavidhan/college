# Global Sprout Library: where things stand and what needs deciding

**Basis.** Checked by reading `origin/main` @ `89c38955` (2026-10-30). Builds on:
- the 10/22 sprouts huddle;
- the 10/06 *Sprout categories* plan;
- the 10/06 *AI-generated sprouts: global queue* doc;
- the recent note on consolidating categories.

Nothing here was tested in a running environment. §8 lists what still needs a live check.

**Note.** This replaces the earlier draft. That draft suggested signals the platform doesn't have and can't reliably
capture: a "show me different ones" button, and counting quick removals as rejections. Those points are removed.

Paths below are relative to `packages/`.

---

## 1. What we're trying to do

**From the 10/22 huddle:**
- Generated sprouts are saved only to the creator's club. The goal is a library every student can use.
- It's planned for after launch.
- Ideas raised, not yet decided:
  - a retention rule: keep sprouts used recently or shown a few times, and remove ones repeatedly rejected;
  - search the club library before the global one;
  - check duplicates on the actual code;
  - agree on moderation criteria.

**Already decided in the 10/06 global queue doc:**
- The queue for the global library is Sprout Admin's existing club list. No new queue.
- **Promote stays the only way into the global catalog.** A sysadmin reviews before anything becomes visible across CoCo.
- To add:
  - duplicate grouping across clubs, in the queue and at promote;
  - a suggested category on each generated sprout, prefilled but never applied without a sysadmin;
  - promote carries the sprout's behavior tags over to the global copy.

**Already decided on categories** (10/06 plan plus the recent note):
- One source of truth for categories.
- Signal sprouts and game sprouts become separate categories again (§3).

**None of this has been built yet.** A search of `main` finds no shared category list, no suggested category, no
cross-club grouping, and no editor-type filter on search.

---

## 2. How sprouts move through the system today

### 2.1 A student presses Generate
`/ai/suggest-sprouts` (`coco-server/server/src/endpoints/ai.ts:353`).

- **What gets saved.** Every generated sprout is saved as a club sprout (`community_ai_sprout`), after a duplicate check against that club (`ai.ts:1420-1636`).
- **Who can see it.** It's visible straight away to every member of the club, under "Sprouts by friends" and in search. There's no review step.
- **Prompt history.** The prompt and the tiles shown are saved as a prompt group (`ai.ts:1120`). This feeds "Your sprouts / Sprouts by friends".
- **Projects with no club save nothing.** Both saves stop early when the jam has no club (`ai.ts:1120`, `ai.ts:1429`).
- **The editor always asks for new sprouts.** It sends `forceGenerate: true` (`coco-gui/.../effects-panel.jsx:2712`).
  The server's "skip generation when the library already matches" path (`ai.ts:458-462`) is never used by the editor.

### 2.2 How a sprout reaches the global catalog
The global catalog is `space_asset` rows with no club. There are two ways in, both staff-only, in the private admin
app (`coco-admin`, e.g. admin.dev.coco.build):

1. **Hand-made.** "Create Global Sprout" opens `/effects` (Effects Explorer).
2. **Promote.** Sprout Admin (`/sprouts`) → "Latest Club" or "By Club" → open a sprout → Promote with categories and
   tags (`coco-admin/.../SproutAdminPanel.tsx:416-450`; server `coco-server/server/src/services/sprout-admin.ts:448`).
   Promote copies the code, title, emoji and description into a new global row. **It does not copy the creator's
   name.**

**Other Sprout Admin actions:**
- archive, unarchive or delete a club sprout;
- turn a global sprout on or off ("live"), or delete it;
- "Review Feature Requests".

**Feature requests:**
- A student can "Submit to CoCo team" on their own sprout, behind the `sprout_curation` flag (`effect-preview.js:187`,
  `effects-panel.jsx:1409`).
- This flags the sprout and emails sysadmins (`ai.ts:1005-1040`, `ai.ts:1335`).
- There's no "resolved" state afterwards.

### 2.3 What the editor shows
- **Category rows.** These come from the whole global list. The editor shows the copy saved in the browser first, then
  re-downloads the full list on every load (`coco-gui/src/reducers/media-library.js:162-188`).
- **Search** (`GET /shared/effects/search`). Searches the global catalog and the student's club at the same time, then
  merges both into one list ranked by a single score (`coco-server/server/src/services/assets.ts:1659-1910`;
  `effects-panel.jsx:1731-1754`).
- **"Try these" on main:** up to 2 club sprouts reused, plus generated ones (`ai.ts:526-543`).
- **"Try these" on the sprouts-panel branch** (`feat/sprouts-panel-changes`, not merged): generated sprouts only, as
  agreed in the huddle. Library matches move to "Search results".

---

## 3. Categories today

**Stored categories** in the global catalog. Counts are from `db/starter-effects-seed.sql`, which was refreshed from
the dev catalog on 2026-09-20 and holds 52 rows:

| Stored category | What's in it | Count |
|---|---|---|
| 1. Animations | block sprouts | 8 |
| **2. Create with Friends** | **signal sprouts** (send code or a sprite to a jam-mate) | 6 |
| 3. Art and Effects | block sprouts | 6 |
| **4. Multiplayer Games** | **game sprouts** (4 block, 1 sprite) | 5 |
| 5. Live Video | block + sprite sprouts | 5 |
| 6. Interactive Stories | block sprouts | 5 |
| Getting Started / Motion / Drawing | p5 sprouts | 4 each |
| Video | video canvases | 5 |

**Problems:**
1. **Signals and games are merged into one row.** The editor renames both "Create with Friends" and "Multiplayer
   Games" to one "Multiplayer" row (`effects-panel.jsx:119-123`). This came in with PR #124 (*COCO 74 AI Sprouts
   Search V2*, 2026-08-27); before it, they were separate. The recent note asks for:
   - **Multiplayer** = the signal sprouts (from "Create with Friends");
   - **Games** = the other game sprouts (from "Multiplayer Games").

   The 10/06 plan called these *Connections* and *Games*, so the label needs confirming (§7).
2. **Three places define categories, and they disagree:**
   - **Effects Explorer (`/effects`):** free text, "Press Enter to add a new category" (`EffectsExplorer.tsx:694-707`).
   - **Promote dialog (`/sprouts`):** only strings already in the catalog (`SproutAdminPanel.tsx:189`, `:1298-1312`).
     The server also rejects new ones (`sprout-admin.ts:491-508`).
   - **Editor:** its own rename map and display order (`effects-panel.jsx:111-123`).
   - Also: `lib/libraries/effect-tags.js` defines another list, but nothing imports it.
3. **Every row repeats its category in its tags** (52 of 52 in the seed), and the editor groups by tags *and*
   categories (`effects-panel.jsx:4851-4865`).
4. **Search isn't filtered by editor.** The request sends no asset types (`effects-panel.jsx:2450-2456`), and the
   server doesn't filter by them either. A p5 sprout can show up in blocks search, and the other way round.
5. **Generated sprouts have no category,** and the generation prompt never mentions categories.

---

## 4. The huddle ideas, checked against the code

### 4.1 Duplicate checks: "check the actual code"

**What exists:**
- **Generated sprouts:** a match on **title + type**, within one club (`coco-server/server/src/dao/community-ai-sprouts.ts:38`,
  `ai.ts:1469`).
  - *Correction to the 10/06 queue doc:* the user + title + code hash (`computeUserContentHash`) applies only to
    sprouts students create or edit by hand (`ai.ts:1209`), not to generated ones.
- **A text-similarity check** (title, summary, description, tags) at 0.85, within one club (`ai.ts:1546-1599`). If
  that check fails, the sprout is saved anyway.

**What's missing:**
- Nothing compares sprouts across clubs.
- Nothing compares at promote, so a near-copy of a global sprout can be promoted again.
- Nothing compares the code itself.

**A starting point already exists in the editor:** `computeScriptStructureHash` (`coco-vm/src/engine/blocks.js:1272`).
- It fingerprints a script's shape: opcodes, inputs, field values, and numbers reduced to their sign.
- It ignores block ids, but **keeps variable names**.
- It runs in the editor on placed blocks, not on the server's stored code.

### 4.2 Search order: "club library before global"
- Both are already searched **at the same time** after one shared text-embedding step (`assets.ts:1697-1724`).
  Searching the club first wouldn't make results faster. "Club first" is a question of **ranking**: today both are
  merged by one score (`effects-panel.jsx:1748-1753`).
- **Global sprouts are found mostly by word match.** Meaning search skips rows with no embedding
  (`coco-server/server/src/dao/space-assets.ts:555-560`). Promoted sprouts never get one, and neither do the
  local/preview seed rows (§5.3).

### 4.3 Retention: "keep if used or shown recently, remove if rejected"

What the platform records today:

| Record | Per sprout? | Notes |
|---|---|---|
| `sprout_suggestion_engagement` | **No** | Totals only: user, club, reused/generated, shown/applied. |
| "Applied" events from the editor | **No** | On main, adding a "Try these" tile logs nothing (`effects-panel.jsx:3091`; tiles lack the flag, `:1637-1722`). Only the "All AI sprouts" section logs, always as "generated". |
| PostHog `Sprout_Selected` | Title only | Titles aren't unique (`block-effects-panel.jsx:76,105`). Kept in PostHog, not our database. |
| Script tag in saved projects | Club sprouts only | Adding a club sprout tags its script with the sprout id (`coco-gui/src/lib/sprout-payload.js:93`). The tag is saved in the project file. Global and freshly generated sprouts get no tag. |
| Prompt-group items | Library sprouts shown in "Try these" | Records id, type and position for each prompt (`coco-server/server/src/dao/community-ai-sprout-generation-groups.ts:68-80`). Generated tiles have no id. **Once the sprouts-panel branch merges, "Try these" has no library sprouts, so this trace disappears.** |
| Rejection | **None** | No button. A quick removal isn't a reliable signal either: we can't tell whether the student edited the sprout first, or just changed direction. |

**Removal today is manual:** archive or delete club sprouts, and turn global sprouts off or delete them, in Sprout
Admin. **No background job touches sprouts.** Existing workers handle moderation evidence, reports, handles, and
jams.

**So any automatic keep/remove rule first needs per-sprout records** of at least "added" and probably "shown". What
would count as a negative signal is an open question.

### 4.4 Moderation: "what may go global"
- **The prompt goes through two checks** (`ai.ts:389-398`):
  1. a word/rules filter;
  2. an AI classifier, which **allows** the prompt if it errors or gives no clear answer
     (`coco-server/server/src/services/ai-moderation.ts:60-68`).
- **Generated output is never screened:** titles, descriptions, speech text, signal popup titles.
- **Sprouts students create or edit are never screened either.**
- **Promote has no automatic screening.** The sysadmin reviewing it is the check.
- **Hand-made global entries are screened** (`assets.ts:286,398`).
- **Some sprouts can't work for others:**
  - Signal sprouts can target **one specific jam-mate**: their sender or receiver can be a classmate's persona id
    taken from the project (`coco-server/server/src/services/ai.ts:3606-3636`, `:3884-3891`).
  - Sprite sprouts don't store their image, so search already leaves them out (`assets.ts:1754-1761`).

### 4.5 Privacy
- **Creator names are stored and shown to the club.** Each club sprout stores the creator's display name, which falls
  back to first and last name (`ai.ts:1433-1444`). The panel shows "Prompt by {name}" (`effects-panel.jsx:3867`).
- **Prompt groups keep the raw prompt.**
- **Deleting a user leaves their sprouts.** The sprout table has no foreign key to users or clubs.
- **Club sprouts can be read without signing in** (§5.1).

---

## 5. Problems to fix first, whatever we decide

1. **Club sprouts can be read without signing in.**
   - `GET /shared/effects/search` accepts a signed-out request (`endpoints/assets.ts:35-47`, `optionalJwtMiddleware`).
   - It takes `communityId` from the address and searches that club without any membership check
     (`assets.ts:1705-1715`).
   - The response includes each sprout's creator id, creator name and code
     (`coco-server/shared/src/endpoints/assets/types.ts:138-141`).
2. **Adding a sprout to a club doesn't check membership.**
   - `POST /ai/community-sprouts/:communityId` (`ai.ts:962`, `:1181`) has no check of its own.
   - The only check comes from the AI-policy middleware, and only when `COCO_AGE_SCREEN_ENABLED=true`
     (`services/age-screen/ai.ts:13-49`).
   - Staging forces it on (`coco-infrastructure/env/staging/ecs/terragrunt.hcl:88`). **Production's value isn't in
     code, so it needs checking.**
   - The same applies to `GET /ai/sprout-script-metadata/:sproutId`.
3. **Promoted global sprouts never get an embedding.**
   - Promote writes none.
   - The only writer, `scripts/generate-effect-summaries.ts`, skips rows that already have a summary, and promote
     always sets one (`:203-211`).
   - The local/preview seed has summaries but no embeddings, so meaning search finds no global sprouts there at all.
4. **The feature-request email links to a retired page.** It links to `/app/admin/sprouts` on the public site
   (`ai.ts:1375`). The public app no longer has admin pages (commit `0ebcca50`); Sprout Admin is in the private admin
   app now.
5. **Search isn't filtered by editor type** (§3, item 4).
6. **Sprout Admin actions aren't written to the moderation log.** Other staff actions are.

**Also answering an open item from the 10/06 doc:** a sysadmin **cannot** edit another student's sprout through the
normal edit route. It rejects anyone but the owner (`ai.ts:1254`).

---

## 6. Changes since the 10/06 docs

- **Staff tools moved** out of the public app into the private admin app (`coco-admin`). "Latest Community" is now
  "Latest Club", and "By Community" is now "By Club".
- **The editor's model and generation pickers are gone.** Those settings now live in Sprout Admin → Generation
  Settings (#296, #291).
- **Promote now clears the server caches** for the global list and the club asset lists
  (`sprout-admin.ts:221-229`). The editor re-downloads the global list on every load.
- **Content hash correction** (§4.1).
- **The categories table** in the 10/06 plan still matches the catalog (§3).

---

## 7. Questions for the team

1. **Approval.** Does the global library stay human-curated, with promote as the only way in, as the 10/06 doc
   decided? Or should some sprouts join automatically? If automatically, what has to be true first?
2. **Categories.**
   - Which labels: "Multiplayer" + "Games" (recent note), or "Connections" + "Games" (10/06 plan)?
   - Do we do the category clean-up (one list) before the global library work?
3. **Retention.**
   - Keep removal manual in Sprout Admin, or add automatic rules?
   - If automatic, which per-sprout records do we add ("added", "shown")?
   - What counts as a negative signal, given we have no feedback button and quick removals aren't reliable?
4. **Search order.** Should club results always rank above global ones, or keep one merged score?
5. **Duplicates.** Should "same sprout" mean the same code shape (building on the editor's structure fingerprint),
   similar text, or both? And should the check run across clubs in the queue, at promote, or both?
6. **Moderation.** Is sysadmin review enough before a sprout goes global, or should generated text also go through
   the existing moderation engine automatically?
7. **Sprouts that can't travel.** Should signal sprouts aimed at a specific student, and sprite sprouts without an
   image, be kept out of the global library?
8. **Migration.** Start the global library from what's promoted after launch, or bring in existing sprouts?
9. **Privacy.** Does sharing student-made sprouts across clubs need a privacy or legal review?

---

## 8. Needs a live check

- **The signed-out search leak (§5.1).** Confirm on staging with a signed-out request and a known club id.
- **Production's `COCO_AGE_SCREEN_ENABLED` value (§5.2).**
- **Whether dev and production global sprouts have embeddings.** This needs a database query; code and the seed say
  no.
- **Where the feature-request email link lands (§5.4).**
- **The admin pages at admin.dev.coco.build.** I couldn't open them because they need staff sign-in. The descriptions
  here come from the admin app's code.
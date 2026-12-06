---
name: manychat-automation-ops
description: Set up, inspect, and maintain ManyChat social automations using official APIs for supported contact and flow actions and the signed-in browser for dashboard-only configuration.
metadata:
  memory_tags:
    - domain:social-media
    - workflow:manychat-automation
    - skill_role:operator
    - repo_boundary:tools
---

# ManyChat Automation Ops

Use this skill for ManyChat comment-to-DM campaigns, existing flow invocation,
contact fields/tags, and automation maintenance. Read
[capability boundaries](references/capabilities.md) when selecting an API or
working with templates. Recheck the official schema before execution; channel,
account, plan, and messaging eligibility can differ.

## Establish the intended change

Resolve the signed-in workspace and connected channel, the exact target post
or campaign, trigger/keywords, approved copy and destination link, and intended
state (draft, live, updated, or stopped). Inspect existing automations and
preserve the user's selected opening DM, follow request, email collection,
reengagement/follow-up, timing, and targeting options. Ask only for missing
choices that materially affect execution.

When the user asks to repeat an existing campaign, reuse its observed sequence
and selected options before changing resource copy or links. Do not add a new
opening step or redesign the funnel by default. A caption keyword does not
require keyword-only matching when the creator prefers any comment on a
specific post. Keep creator-specific trigger preferences and source-flow copy
in the private adoption layer, not this reusable skill.

For repeated dashboard campaigns, prefer My Automations → the approved source
automation's row menu → Duplicate. Verify the copy has a distinct identity and
is inactive before editing its requested context, messages, links, and targeting.
Preserve the source automation. The row menu differs from the automation page's
More Actions menu; if duplication is unavailable, use the matching template.
Inspect Edit mode for the actual opening DM and button: summaries and phone
previews can omit that step, so their omission does not prove it is disabled.

Draft preparation is not permission to Go Live, Update a live automation, send
a flow/message, or change campaign ownership. Honor existing explicit
approval for the exact copy, audience/recipient, and action; otherwise prepare
a concrete reviewable result and obtain approval at that boundary. Do not
connect channels, change account types, grant access, or change billing unless
separately requested. Login/security prompts follow the computer-use tool's
confirmation policy.

## Prepare before publication

For a planned release with a comment-to-DM promise, complete the matching
campaign preparation before the media upload. Read the exact spoken CTA and
verify every promised resource, discount and destination from source evidence.
When the creator selects next-post targeting, prepare that scope in advance;
check existing next-post reservations and overlapping providers first. Do not
replace an active reservation. Go Live before posting requires authorization
for the exact delivery copy, links and next-post audience. An inactive draft
is prepared, not ready to deliver. After the Reel is posted, verify the new
campaign bound to that exact Reel and preserve delivery-test limitations.
If no campaign CTA exists, record the applicable existing/default readiness
state without inventing a new DM campaign.

## Select the supported surface

- Use documented HTTP API operations for supported reads and authorized
  contact/tag/field changes or invocation of an **existing** flow. There is no
  assumed ManyChat CLI. Do not use browser cookies as API credentials or replay
  undocumented dashboard requests.
- Creating/editing flow nodes, comment triggers, Quick Automations, publishing,
  stopping, and configuring/installing templates use the signed-in,
  user-controlled browser unless a current official endpoint explicitly
  supports the exact operation.
- For dashboard actions use `mcp__cua_repl.js` and its documented `cua` APIs.
  Before opening or borrowing browser tabs, follow the
  [task-owned tab lifecycle](../social-screen-control-ops/references/browser-tab-lifecycle.md)
  through the final checkpoint.
  Initialize with a single discovery/selection call and read the returned
  documentation. Prefer the user's requested browser or existing signed-in
  session; otherwise follow the environment's browser default. For this
  workflow use accessibility/native input and screenshots, not Playwright,
  Playwright locators, a managed browser, page-injected scripts, or hidden
  network endpoints. If browser tab input is DOM-only, use the native browser
  app through `cua.getApp` instead. If no approved surface works, report the
  blocker. Read fresh UI state after actions before selecting new controls.

## Dashboard configuration

For Instagram comment-to-DM, use Automations → My Automations → New Automation
→ Auto-DM links from comments (or the appropriate existing Quick Automation).
Use the observed UI and current official guide, not assumed fixed labels.

Verify specific/any/next-post scope, keyword matching, public replies, opening
DM/button, link, email collection, follow request, and follow-up settings in
preview. Preserve optional selections; disabling the opening DM can remove
email collection and follow-up functionality. Only one next-post automation
can be active at a time. Inspect overlaps and ordering before activation.

Do not assume an Instagram specific-post trigger takes precedence over an
any-post trigger, or apply Facebook precedence rules to Instagram. Check the
current channel-specific documentation and saved targeting. Keep an overlapping
default inactive until priority or exclusions are verified; duplication alone
does not prevent competing replies. Reuse prior delivery evidence for the
supported flow pattern while verifying changed configuration and resources.

Treat activation as handling future qualifying events. Do not promise replies
to old comments or run retrospective sends without a separate authorized,
eligible recipient plan. Repeated comments may not retrigger. A preview or
saved draft is not proof of delivery or live status.

### Public reply readback for Instagram comment campaigns

Resolve the intended public-reply setting from the approved campaign or creator
profile before inspecting the new flow. On the exact campaign, inspect the
separate “reply to their comments under the post” switch in Edit. If enabled,
verify its nonblank reply variants against the approved copy. After saving,
reopen the campaign and read back the stored switch and variants. Repeat after
changing targeting or binding the published Reel. A live badge, a comments
preview, and successful DMs can each coexist with public replies turned off.

In the private JSON release receipt, under `manychat.public_reply`, record
`saved_enabled` as a boolean and `saved_replies` as the observed strings when
enabled. Keep this evidence alongside the exact campaign and targeting readback.
For enabled public replies, write the exact approved variants in their approved
order to a separate private JSON array file sourced from the approved campaign
brief. Run `python3 <skill-dir>/scripts/check_public_reply.py <receipt.json> --expected on --approved-replies <approved-replies.json>`.
For intentionally DM-only campaigns use `--expected off` without an approved copy file.
A failed check or inaccessible saved setting leaves campaign
readiness unverified. Repair within existing authorization, save, and recheck.
This check verifies recorded configuration. Delivery requires a separate observation.

## API execution and recovery

Use an existing authorized account API token via secure runtime configuration;
Profile API uses a separate profile token. Never print tokens, put them in
URLs/command arguments, or save credentials/contact exports in public files.
Treat generated single-use template installation links as redeemable access
capabilities: store them privately, redact them from public output and receipts,
and share only with the explicitly approved recipient/destination. Generating a
link does not authorize distributing it.
Use `Authorization: Bearer` over HTTPS to the official host. Confirm exact IDs
from documented reads or the visible dashboard; do not guess subscriber IDs,
channel identities, or `flow_ns` values from usernames.

Inspect the current request schema, channel restrictions, consent, messaging
window, response status/body, and rate limits before mutation. Field/tag changes
can trigger existing rules and sends; treat those effects as part of the
approved action. Creating a contact does not manufacture Instagram/Messenger
permission. Never invent opt-in or consent flags.

Record private minimal execution evidence keyed by account/channel, campaign,
recipient, and event. Mark sends pending before dispatch and record confirmed
or unknown outcome afterwards. No documented idempotency key should be assumed:
a timeout or ambiguous send response must not trigger blind retry. Reconcile
using available delivery evidence; otherwise stop and report unknown outcome.
Bound read retries, respect rate limits, and stop on auth/permission/policy
errors rather than trying alternate sending routes.

During a provider handoff, inspect overlapping triggers, define a cutover time,
reconcile already-handled events/recipients and pending sends, then disable the
old path only within approved scope before enabling the replacement. Do not
replay the backlog by default or leave two providers responding to the same
campaign. If old-provider state is inaccessible, hold activation and report
the overlap risk.

## Verification and handoff

For skill validation/audits use synthetic payloads and read-only docs/account
inspection. Do not send messages or change live automations just to test.
For authorized setup, verify saved configuration and intended live/draft state
in fresh UI. Do not require a test recipient or a fresh delivery send for
every campaign. Existing delivery evidence may cover a reused flow pattern;
check the changed resource, keyword, channel and specific-post binding. Run a
new delivery test only when requested or when a concrete unresolved failure
requires it, within the authorized audience and scope. Do not send unsolicited
test messages or infer permission to contact arbitrary people. An API success
response proves request acceptance, not delivery.

Report the automation/action, surface used, preserved options, verified state,
remaining delivery/eligibility limits, and private evidence location. Keep
account IDs, credentials, private history, screenshots, and run receipts in the
user's private adoption layer. Public skill files contain generic guidance only.

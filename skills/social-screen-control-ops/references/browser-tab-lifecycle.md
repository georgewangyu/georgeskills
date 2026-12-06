# Task-owned browser tabs

Apply this contract to user-controlled browser work, including a configured
Microsoft Edge profile. Use the current runtime's documented browser provider
and confirmation rules. A running browser app does not prove that its
exact-tab provider is connected. If the required provider is unavailable,
report the missing capability and preserve the requested browser choice.

## Opening and borrowing

- Before using a tab, distinguish a current-task open from a pre-existing,
  user-selected, borrowed, or other worker's tab. Immediately after an open,
  record the current task or worker session identity, exact provider/browser,
  and returned tab ID together. Keep the handle, purpose and opening result
  in that private task context. URLs and titles may change and convey no ownership.
- Treat a failed, interrupted, or ambiguous open without an exact returned
  identity as unowned for cleanup. A before/after tab count, active position,
  or matching page cannot establish who opened it.
- Record borrowed tabs as protected. Do not close them or navigate them away
  from an unrelated user task. Use an existing tab for the requested work
  when its current state makes that appropriate.

## Final checkpoint

1. Capture the task's usable links, output, submission proof, or blocker first.
   Leave open any pinned tab, any tab the user requested to keep, a review or
   handoff deliverable, active sign-in or user takeover, an unsaved draft, or
   an in-progress upload or submission. Leave it open if another worker or
   the user has taken over, the page's use changed unexpectedly, or ownership
   or pending work is uncertain.
2. Immediately before closing, verify the exact tab in the same provider and
   current context. Use fresh supported evidence to confirm continued task
   control and current disposability, including pin status and whether the
   user now needs to retain it. If the provider cannot establish those facts,
   keep the tab and report the hold. Close only that exact handle or ID if
   the runtime advertises a supported close operation.
   For example, use `Tab.close` only where the live Computer Use documentation
   advertises it for that provider. Keep the tab and report a hold if the
   provider, current identity or exact close is unavailable. A global close,
   active-tab shortcut, window close, process kill, or cleanup in another
   provider cannot substitute for exact closure.
3. Read fresh provider inventory after closing and verify absence of the
   exact ID in the same scope, using `cua.listTabs` where documented and
   applicable. A successful close return or an unavailable/partial inventory
   alone does not prove absence. If that read fails, report unverified closure
   without closing again or switching providers. If the tab was already
   independently absent, record that separately. Report which tabs were
   closed and verified, which were retained or could not be verified, and the
   reason. Continue using the runtime's existing browser-activity completion
   marker and ordering after verification or handoff. Completion and
   deliverable/handoff marking do not close tabs.

Run the same bounded checkpoint on ordinary success, failure or a graceful
cancellation when the runtime still permits cleanup. Honor an immediate stop
or pending manual takeover without further browser actions. A hard cancel or
provider disconnect may prevent cleanup. A later continuation may only act on
still-proven tabs in the same authorized task. Use no background sweeper or
global retrospective cleanup.

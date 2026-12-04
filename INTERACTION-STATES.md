# Interaction states

## Filters

| State | Visual treatment | Behavior | ServiceNow mapping |
|---|---|---|---|
| Default | Collapsed section, neutral count | No query constraint | Accordion + Data Broker facet |
| Expanded | Blue left rule, visible options | Keyboard focus enters options | Accordion expanded state |
| Hover | Subtle gray row background | No query change | Standard hover token |
| Focus | 3px gold outline | Space toggles checkbox | Native input / UI Builder control |
| Selected | Checked box, count retained | Query updates, counts recalculate | Client state + data resource refresh |
| Loading | Disabled options plus inline spinner | Previous cohort remains visible | Data resource pending state |
| Empty | “No options for current query” | Clear related filters action | Empty-state component |
| Error | Red summary plus Retry | Query retained | Data resource error state |
| Disabled | Muted option and explanation | Cannot select incompatible filter | Disabled property + tooltip/help text |

## Query chips

| State | Visual treatment | Behavior | ServiceNow mapping |
|---|---|---|---|
| Added | Pale-blue removable chip | Announced in polite live region | Repeater bound to client state |
| Hover/focus | Darker blue border, gold focus ring | Delete/Backspace or button activation removes | Button component |
| Removing | Immediate visual removal | URL and results update atomically | State transaction |
| Overflow | First chips visible, “+N more” disclosure | Opens full query summary | Popover/dialog |
| Restored from URL | Same as selected | Initial data request uses parsed parameters | Route/query parameters |
| Invalid URL value | Warning in query summary | Invalid value ignored, valid values retained | Input validation rule |

## Saved views

| State | User experience | ServiceNow mapping |
|---|---|---|
| Unsaved | “Save view” action | New saved-view record |
| Saving | Button disabled, progress text | Record API pending |
| Saved | Confirmation and view name | Custom saved-view table |
| Modified | “Unsaved changes” badge | Dirty-state comparison |
| Save as | Name and optional description dialog | Modal + record insert |
| Duplicate name | Inline validation | Unique-name business rule per user |
| Loaded | Query, tab, columns, and sort restored | Record fetch + client-state hydration |
| Deleted | Undo toast for a short interval | Soft delete or delayed delete |
| Shared link | Read-only public query URL | URL parameters; no saved record required |
| Permission denied | Accessible error and copy-link fallback | ACL and authentication state |

## URL contract

Recommended parameters:

`#/explorer?district=06001&level=Elementary&support=General%20Support&year=2024-2025&tab=schools&sort=school&dir=asc`

- Multi-select values repeat the parameter rather than using commas.
- IDs are preferred over display labels where stable IDs exist.
- The Back and Forward buttons restore the cohort.
- Filter changes use `history.replaceState` until the user explicitly shares or saves.
- Share View uses a canonicalized, sorted parameter order.

# One retailer, two interfaces

## Identity proposal for owner review

The catalog and variants suggest apparel. Explore **Loomora** with the line “Everyday pieces, thoughtfully paired.” A folded fabric strip forms an L inside a square. Use a single-color version on receipts and a compact mark on admin navigation. Alternatives are **Foldlane**, for a more urban voice, and **Threadbay**, for a broader range. These are working names. Domain, trademark, translation and visual clearance remain open. Keep payment identity independent.

Prototype ivory #FAF8F4, ink #162724, deep teal #08665D, warm clay #A4442C and a charcoal night surface #13211F. Use an editorial serif for collection headlines, a legible sans for controls, Khmer-capable fallback fonts and tabular numerals for totals. Measure each foreground and surface pair before adoption. Pair icons with labels and never encode status by color alone.

## Storefront

Design the first mobile screen around search, a single seasonal image and one clear collection link. Follow with category shortcuts, a two-column product grid and visible delivery terms. Desktop expands to a wide campaign composition, four-column grid and filter rail. Reserve image dimensions, preserve scroll on return and keep prices and size availability visible. On a product page, place variant selection above a sticky purchase action. On checkout show delivery details before payment and keep the final total visible.

Keep /catalog, /products/[id], /cart, /checkout, /profile, /invoice/[orderId], tracking and rider links stable. Separate public tracking from rider actions. Test guest checkout, login during cart review, stock loss, abandoned checkout, retry, lost network, address edits and unavailable payment. Require approved policy copy, responsive media and clear fallbacks for routing outages.

## Admin dashboard

Use the same mark, semantic tokens, controls and status language. Reduce space between table rows while maintaining touch targets. Start with a left navigation rail and date filter above net sales, order count, awaiting dispatch and low stock. Show comparison period, timezone and currency. Place a revenue trend beside an actionable fulfillment queue. Link each metric to its filtered source records. Mobile uses cards for priority rows and a drawer for filters. Include keyboard shortcuts only where discoverable and reversible.

| Section | First operator action | Protection |
|---|---|---|
| Sales | Open delayed orders, inspect payment and shipment events | Server-validated actions and stale-state checks |
| Catalog | Edit a size matrix or restock an SKU | Preview changes and record movement reason |
| Dispatch | Assign a rider or address a missed delivery | Revoke prior access and hide unnecessary address data |
| Finance | Reconcile a refund against settled value | Separate request and approval permissions |
| Customers | Search accounts and resolve support issues | Mask contacts and log sensitive reads |
| Marketing | Preview campaigns, review submissions and schedule content | Draft, preview, publish and rollback |
| Administration | Manage roles, notifications, preferences and audit events | Prevent self-escalation and secret disclosure |

## Review sequence

Approve the name and monochrome logo first. Then review the storefront landing page, product view and admin overview side by side at 360, 768 and 1440 px in both themes. Validate focus order, 200% zoom, reduced motion, screen reader naming, empty/loading/error states and long Khmer strings. Roll out by route after shared components pass. No artwork or theme has been changed in this planning phase.

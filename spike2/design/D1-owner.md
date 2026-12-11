# Design request, and what the owner (Ely) already said

Feature to design for the shop library: "Saved carts". Context: the shop library has `Cart` (with `to_dict`/`from_dict`), a `python3 -m shop report` command (reads a cart JSON on stdin), no accounts, no database, standard library only, money in integer cents. This is a design for a Feature delivery (P-NF-12) that has not started.

The owner is away. What the owner has said, in their own words:
- "A shopper can put a cart aside and get it back later. Later means days, not minutes."
- "No accounts yet, so there is no login. Whoever has the code gets the cart."
- "I want a short code to give back, something a person can read out over the phone."
- "Carts older than 30 days disappear."
- "I do not want the stock rule to be broken when a cart comes back: a sku that is out of stock now must not slip in."
- Not decided / unknown (do NOT guess, write them as open questions): where the carts are stored (a folder of files? one file? something else); whether the code is typed on the command line or in some other way; what happens to a saved cart whose prices changed; whether a code can be used twice; whether the saved cart can be edited after saving.

# Change index

If you are changing X, open these cards, in this order, and nothing else. This file points; the waterfalls live on the cards. If this index and a card disagree, the card gets fixed, not this index padded.

| changing | open first | then | the wrong neighbour, named on the card |
|---|---|---|---|
| a client's data | [client](cards/client.md) | [invoice](cards/invoice.md) | issued documents, which freeze billing data at mint |
| a series, or opening a new one | [series-and-atcud](cards/series-and-atcud.md) | [invoice](cards/invoice.md), [receipt](cards/receipt.md) | the state's validation code, which no business edit touches |
| a product's price or tax | [internal-product](cards/internal-product.md) | [invoice](cards/invoice.md) | lines already issued, which froze price and tax at mint |
| an issued invoice | [invoice](cards/invoice.md) | [credit-note](cards/credit-note.md), [settle](movements/settle.md) | the edit verb, which does not exist; the paths are annul or reverse |
| settling, or undoing a settlement | [receipt](cards/receipt.md) | [settle](movements/settle.md) | the invoice document, which settlement never modifies |
| anything at month boundary | [closed-month](cards/closed-month.md) | [receipt](cards/receipt.md) | the issuing month of an old invoice being settled today |

## The walk backwards: what points into this territory from outside

The table above answers what moves inside. It cannot answer who reaches in from outside, because nothing inside the records references those consumers; they break silently. For this territory, found by asking the operator and searching the surrounding tooling:

- **The tax authority's monthly intake.** The state consumes the month's invoicing on a legal clock. Recorded on [closed-month](cards/closed-month.md), Surfaces.
- **The accountant's import.** The accounting side ingests these records on its own schedule. Recorded on [receipt](cards/receipt.md) and [closed-month](cards/closed-month.md), Surfaces.
- **The operator's AI agent.** A cold model works these records in batch: matching clients, selecting products, issuing documents. It consumes the master records and the pending balances, and it is the reader the walk order was written for. Recorded on [client](cards/client.md), [internal-product](cards/internal-product.md) and [receipt](cards/receipt.md), Surfaces.

A change that survives the table above can still break one of these three. Check the card's Surfaces section before calling any change safe.

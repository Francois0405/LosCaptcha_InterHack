# Data privacy review

## Promotion status

**Do not promote this repository publicly until the challenge data owner confirms redistribution rights and the checked-in material has been reviewed and remediated by the owner.** The repository contains operational delivery datasets. This report identifies file paths and schema categories only; it intentionally contains no record values.

## Affected paths and field categories

The CSV and JSON files below contain overlapping data exports. Schemas include customer identifiers and names, street address, postcode, municipality, delivery and transport identifiers, delivery dates, driver fields, time windows, product/material identifiers, descriptions, quantities and route/zone information.

| Paths | Information categories observed in schema |
|---|---|
| `static/csv/Direcciones.csv`; `static/assets/direcciones.json` | Customer identifier/name, street, postcode, municipality |
| `static/csv/Hackaton.csv`; `static/assets/detalle_entrega.json` | Delivery/transport/date, recipient, address, material, product description, quantity, municipality and route/zone fields |
| `static/csv/Cabecera Transporte.csv`; `static/assets/cabecera_transporte.json` | Delivery/transport identifiers, creation date, driver and recipient fields |
| `static/csv/HorariosEntrega.csv`; `static/assets/horarios_entrega.json` | Customer/debtor, sales attributes, delivery weekday/shift and delivery time windows |
| `static/csv/MaterialesZubic.csv`; `static/assets/materiales_zubic.json` | Material/product identifiers, manufacturer and storage/location fields |
| `static/csv/ZM040.csv`; `static/assets/zm040.json` | Material identifiers, product descriptions, barcode, dimensions, volume and weight fields |
| `static/csv/Zonas.csv`; `static/assets/zonas.json` | Customer/transport zone identifiers and route/zone labels |

## Handling

- No data was deleted, rewritten, anonymised or removed from Git history.
- Public redistribution rights were not established from the local repository.
- The repository owner should confirm written permission, review every data export and its history, and perform any required remediation manually before public promotion.
- Keep the repository private until that review is complete if authorization cannot be confirmed.

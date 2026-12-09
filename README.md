# nanoBeemesPro Reader – Home Assistant Integration

*English | [Deutsch](README.de.md)*

Custom integration for the **BSED nanoBeemesPro** meter reading head (also known as We Share Energy reading head).

Reads data locally via `http://<IP>/emeter.json` – no cloud subscription required.

## Sensors

| Sensor | OBIS | Unit |
|---|---|---|
| Active power | 16.7.0 | W |
| Export power (effective) | – | W |
| Import power (effective) | – | W |
| Export power (raw) | 16.7.0 | W |
| Import power (raw) | 16.7.0 | W |
| Total energy import | 1.8.0 | kWh |
| Energy import tariff 1 | 1.8.1 | kWh |
| Energy import tariff 2 | 1.8.2 | kWh |
| Total energy export | 2.8.0 | kWh |
| Energy export tariff 1 | 2.8.1 | kWh |
| Energy export tariff 2 | 2.8.2 | kWh |
| Meter number | – | – |

Each sensor carries its OBIS code as the `obis_code` attribute (raw sensors additionally with `raw: true`). Every OBIS sensor also has a raw variant (suffix "(raw)").

The power reading (16.7.0) is negative when exporting (PV surplus).

### Direction sensors (import / export)

Since version 1.4.0, two separate direction sensors are derived from the active power (each ≥ 0 W):

- **Import power (effective)** and **Export power (effective):** The effective active power (real 16.7.0 when available, otherwise delta estimation from 1.8.0/2.8.0) is split into the two directions. This makes these sensors work on meters that do not provide 16.7.0 (e.g. EMH with `emstatus:1`).
- **Import power (raw) / Export power (raw):** Split from the raw 16.7.0 register value (without `power_factor` scaling). Remain `unknown` when the meter does not provide 16.7.0.

## Languages

Since version 1.5.0 the integration follows the language configured in Home Assistant: the configuration flow and entity names are provided in English (`translations/en.json`, complete fallback) and German (`translations/de.json`). Entity names are resolved in the server language when an entity is first created; existing `entity_id`s remain unchanged.

## Installation

1. Copy the `nanobeemespro_reader` folder into `<config>/custom_components/`
2. Restart Home Assistant
3. **Settings → Devices & Services → Add Integration → "nanoBeemesPro Reader"**
4. Enter the IP address (e.g. `10.0.3.90`) and choose a polling interval (default: 5 s)

## Energy dashboard

The `1.8.0` (import) and `2.8.0` (export) sensors are configured as `total_increasing` and can be used directly in the HA Energy dashboard under **Grid → Grid consumption / Return to grid**.

## Requirements

- Home Assistant 2026.5 or newer (per `manifest.json`)
- The reading head must be reachable in the same network as HA
- No subscription, no cloud

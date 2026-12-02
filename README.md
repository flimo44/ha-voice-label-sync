<img width="1024" height="559" alt="HA Voice Label Sync" src="https://github.com/user-attachments/assets/6918c5ae-b95b-4d81-9108-7b2cd8acd0fd" />

# HA Voice Label Sync

[![Python checks](https://github.com/flimo44/ha-voice-label-sync/actions/workflows/python-check.yml/badge.svg?branch=main)](https://github.com/flimo44/ha-voice-label-sync/actions/workflows/python-check.yml)
[![Latest release](https://img.shields.io/github/v/release/flimo44/ha-voice-label-sync?include_prereleases&label=release)](https://github.com/flimo44/ha-voice-label-sync/releases)
[![PyPI Downloads](https://static.pepy.tech/badge/ha-voice-label-sync)](https://pepy.tech/projects/ha-voice-label-sync)
[![Downloads/month](https://api.pepy.tech/badge/ha-voice-label-sync/month)](https://pepy.tech/projects/ha-voice-label-sync)
[![Support HVLS on Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-Support%20HVLS-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/plebonhommx)

> **Already using Google Assistant with Home Assistant without Home Assistant Cloud? Easily manage exposed entities using labels.**

For the **manual Home Assistant Google Assistant integration** (without Home Assistant Cloud), use native Home Assistant labels to choose exposed entities. **Select → Review → Apply:** HVLS prepares a Preview automatically after label changes, shows entity-level differences, and only updates production after your explicit review and confirmation.

> [!IMPORTANT]
> **HA Voice Label Sync (HVLS) is not a voice assistant integration.**
>
> HVLS complements the official Home Assistant [Google Assistant integration](https://www.home-assistant.io/integrations/google_assistant/#manual-setup). It does **not** create your Google Cloud project, service account, or Google Home connection. You can select entities, inspect a Preview and manage the YAML **without Google Assistant being connected**; configure Google Assistant separately only when you want to expose the selected entities to Google Home.

**Latest published stable:** [`v1.4.2`](https://github.com/flimo44/ha-voice-label-sync/releases/tag/v1.4.2) (published on 2026-12-02). Download the release ZIP from [GitHub Releases](https://github.com/flimo44/ha-voice-label-sync/releases).  
**Python core dependency:** `ha-voice-label-sync==0.3.9` (published on PyPI and required by the Home Assistant integration's `manifest.json`).

## 🔌 v1.4.2 — Z-Wave child devices keep their room

- **Rooms:** entities of multi-output Z-Wave modules (for example a Fibaro FGS-221) no longer end up in "No area". Home Assistant 2026.11 moves each output to its own child device; HVLS now reads them, and a child device without an area inherits the area of its parent module (never the area of a gateway such as the Z-Wave stick).
- **When it shows up:** only with Home Assistant 2026.11 or later **and** zwave-js-server 3.11 or later (an up-to-date Z-Wave JS UI). On a Home Assistant already up to date, the problem typically appears right after updating Z-Wave JS UI.
- **Refresh:** the refresh button now recalculates a pending label proposal with the current Home Assistant data, keeping your selection.
- No Python core change: v1.4.2 still requires `ha-voice-label-sync==0.3.9`.

## 🏷️ v1.4.1 — Google names follow Home Assistant

- **Names:** the name sent to Google Assistant is now exactly the one Home Assistant displays. Renaming a device, or naming an entity in the UI, is reflected as Home Assistant shows it, and entities without a name of their own (often thermostats) use their device name instead of a name derived from their entity ID.
- **Upgrade note:** the first Preview after updating may show name modifications for exposed entities (typically thermostats or technical names). Review them before Apply, and rename in Home Assistant the ones you want to call differently in Google.
- No Python core change: v1.4.1 still requires `ha-voice-label-sync==0.3.9`.

## 🧩 v1.4.0 — Every Google Assistant domain and a simpler Assistant

- **25 domains:** HVLS now enables every domain supported by the Home Assistant Google Assistant integration, adding `alarm_control_panel`, `button`, `camera`, `event`, `group`, `humidifier`, `input_button`, `lawn_mower`, `media_player`, `valve` and `water_heater`. Like Google Assistant, only `event` entities with the `doorbell` device class are selected.
- **Clearer Entity Management:** an ineligible entity without the HVLS label shows "Ineligible" and no checkbox; one that already has the label keeps its checkbox so the label can be removed.
- **Secure devices:** the Assistant's YAML examples and the README show the optional `secure_devices_pin` (commented out, kept in `secrets.yaml`) for locks, alarms and door, garage or gate covers.
- **Simpler Assistant:** the unfinished "Diagnostics and migration tools (advanced)" are removed; they could not apply anything. The guided Assistant, Backups and Preview cover adoption, reinstall recovery and restores. If `/config/.storage/hvls_migration` exists, nothing reads it any more and it can be deleted.
- **Upgrade note:** entities of the new domains that already carry the HVLS label appear as additions in the next Preview: review them before Apply.
- Requires the Python core `ha-voice-label-sync==0.3.9`, published on PyPI.

## 🌍 v1.3.0 — Six languages and clearer eligibility

- **Translations:** the panel, configuration screens and setup diagnostic are now available in English, French, German, Spanish, Italian and Dutch. The interface follows your Home Assistant language (regional variants such as de-CH or es-419 use the base language); other languages fall back to English.
- **Why an entity is not eligible:** in HVLS Entity Management, each ineligible entity shows its reason as a colored badge (unsupported domain, unsupported sensor class, disabled, hidden, configuration/diagnostic) with a hint on what to fix, such as its current sensor class. With the *Ineligible* filter, one checkbox per reason narrows the list, *only* isolates a reason and *Select all* restores them; the choice is remembered in your browser.
- No Python core change: v1.3.0 still requires `ha-voice-label-sync==0.3.8`.

## 🧭 v1.2.0 — Restore plan and clearer Preview

- **Restore plan:** restoring a backup opens a three-column plan (*Not restored*, *Name or room changed*, *Result for Google*) that starts from the recommended restoration and shows exactly what Google will receive. Entities renamed or moved in Home Assistant since the backup can be restored with their current name and room; entities exposed today but absent from the backup are shown in red and can be kept, one by one or all at once.
- **Consistent figures:** the summary, tab badge, status line and final confirmation use the same counts; each removed entity shows why it leaves the YAML.
- **No duplicate Google names:** an entity that only has a generic name (such as *Temperature*) is prefixed with its device name; names you set yourself are kept.
- **Fixes:** non-Latin or emoji labels no longer match each other, control characters can no longer break the generated YAML, restored files use the HVLS format, and untranslated texts were fixed (*No area*, device subtitle, French options menu).
- Backups made before this version may contain the previous generic names: the restore plan restores those entities with their current name.

## 🔐 v1.1.2 — Security and reliability

- **Safer Google Assistant YAML:** names and rooms are consistently quoted as strings; Unicode whitespace in room comments cannot inject additional YAML entities.
- **Removal safeguards:** deleting at least 3 entities and at least half of the production selection requires an explicit confirmation before Apply.
- **Localized feedback:** the unsafe output-path error is translated in the options flow.
- As always, review the Preview before Apply; the Python core package version is independent of the Home Assistant integration version.

Historical beta milestones and migration notes are documented in [CHANGELOG.md](CHANGELOG.md).

## ✨ V1 stable highlights

- **At-a-glance production status:** green ✓ for entities already present unchanged in production YAML, amber dot for pending additions or modifications and neutral ? when the comparison cannot be trusted. These indicators do **not** confirm Google Home synchronization.
- **Guided Preview / Production workflow:** visible pending-changes warning and explicit, checksum-protected Apply.
- **Safe recovery:** browse historical backups, review a clear restore plan (what is restored, what changed in Home Assistant since the backup and what Google will finally receive), and restore after creating a mandatory safety copy.
- **Live entity selection:** manage the HVLS label, inspect eligibility and open HA entity details without leaving the integration.

## 🧪 V1 beta release history

### v1.0.0-beta.5 — Guided workflow and quick removal

- **Pending changes alert:** when a valid, actionable Preview differs from production, Statistics displays a prominent warning with the number of entity changes awaiting review and a direct **Open Preview** action.
- **Quick HVLS removal:** in Statistics, expand a domain or area and uncheck **HVLS** beside a selected entity. The same confirmation and concurrency-safe registry update used by Entity Management applies. Both views refresh after successful removal.
- **Automatic Preview refresh:** after a label change, HVLS reloads the current Home Assistant registry, regenerates the Preview and updates statistics. **It never automatically applies production changes.**
- The visual warning respects reduced-motion accessibility preferences.

### v1.0.0-beta.4 — Backup browsing and protected restoration

- **Backups** tab with timestamps, file sizes and entity counts.
- Select a backup to review directional differences with production, including added, removed, modified and unchanged entities, with field-level detail.
- Explicit administrator-only restore, SHA-256 validation of backup and production, **mandatory pre-restore safety backup**, YAML validation and atomic replacement.
- Restoring changes **only** the generated Google Assistant YAML, never Home Assistant entity labels or registries.
- Expand Statistics by domain **and** by area; the **Without area** bucket is last.
- Open native Home Assistant entity details from Statistics, Entity Management or Preview change lists.

### V1 panel at a glance

Four main tabs: **Statistics**, **HVLS Entity Management**, **Preview**, **Backups**. **Excluded entities** appears as an additional tab only when needed.

**Select → Review → Apply → Restore if needed.** You can select or deselect entities using the native HA label, inspect differences and explicitly apply the reviewed Preview. Applying changes to production remains separate from editing labels. The backup history provides a recovery path if necessary.

The guided Google Assistant cloud project, DNS/HTTPS and Google Home setup wizard remains **planned for V2**; it is not implemented in these beta releases.

## ✨ Why HVLS?

Maintaining large Google Assistant `entity_config` sections by hand is tedious and error-prone. HVLS lets you select entities using a Home Assistant label and review proposed changes before writing them.

- 🏷️ Select entities through Home Assistant labels
- 🏠 Resolve names, areas and devices from **live Home Assistant registries** in the native integration
- 🏷️ Avoid duplicate Google names: an entity that only has a generic name (such as *Temperature* or *Humidity*) is prefixed with its device name; names you set yourself are kept as typed
- 👀 Generate a dedicated Preview and inspect statistics by domain and room, including labeled entities in non-enabled domains
- 🔍 See excluded entities and the reasons they were filtered out
- ⚙️ Open the integration configuration from the Preview panel
- 🎨 Identify Preview generation and production application with distinct blue and green actions
- 📊 Compare the Preview with the current production YAML (added, removed, modified, unchanged)
- 🚨 Highlight pending changes with a shortcut to the Preview tab
- ☑️ Remove labeled entities directly from Statistics (by domain or area), with confirmation
- 🗃️ Browse, compare and safely restore previous production YAML backups
- ✅ Apply a reviewed Preview with SHA-256 change detection
- 💾 Preserve the previous configuration with optional automatic backups and retention
- 🔒 Apply production changes only after explicit review in HVLS Preview; legacy direct generation is disabled
- 🔌 Keep the architecture open for future voice assistant backends
- 📦 Install from the HACS/Marketplace catalog using the release ZIP asset
- 🧹 Use a content-based SHA-256 fingerprint in the panel JavaScript URL to reduce stale browser caching (available since v0.3.10)

## 📸 Screenshots

The screenshots show the current interface in English: integration settings, the Google Assistant check, the HVLS panel (Statistics, Entity Management, Preview, Backups), the restoration plan and the generated YAML.

### HA Voice Label Sync settings

<img width="690" height="490" alt="HA Voice Label Sync integration configuration in Home Assistant" src="https://github.com/user-attachments/assets/d3d63114-94c9-4006-99b0-8ba87a2a668b" />

<img width="391" height="454" alt="HA Voice Label Sync settings in Home Assistant" src="https://github.com/user-attachments/assets/2c793b8b-ec2e-4051-b131-e3d1be5b063b" />

<img width="463" height="449" alt="HA Voice Label Sync: Check Google Assistant passed" src="https://github.com/user-attachments/assets/54282313-2b09-4f0b-b556-913fcaef69db" />

<img width="391" height="368" alt="HA Voice Label Sync: Check Google Assistant failed" src="https://github.com/user-attachments/assets/5755cfe5-9dcc-47fe-a890-6baf8bcb4c7e" />

### HVLS panel — Statistics

<img width="820" height="805" alt="HVLS panel Statistics tab" src="https://github.com/user-attachments/assets/266dfba3-eef0-4b9f-aa2c-6150d545bd42" />

### HVLS panel — Entity Management

<img width="813" height="585" alt="HVLS panel Entity Management tab" src="https://github.com/user-attachments/assets/8a7eaa9e-7a6f-43e0-a6f6-10e6655987f9" />

### HVLS panel — Preview

<img width="822" height="671" alt="HVLS panel Preview tab" src="https://github.com/user-attachments/assets/e9e675d0-c054-4d2f-a795-11ce2b6d62a8" />

### HVLS panel — Backups

<img width="828" height="526" alt="HVLS panel Backups tab" src="https://github.com/user-attachments/assets/6bd0e771-640b-4bbe-bad8-6ae0ea5abedd" />

### HVLS panel — Restoration plan before Apply

<img width="814" height="594" alt="HVLS restoration plan before Apply" src="https://github.com/user-attachments/assets/6cc639f1-4a92-4078-9e76-b54e4078af7c" />

### Generated YAML

<img width="846" height="387" alt="Generated Google Assistant YAML" src="https://github.com/user-attachments/assets/2cae9d3d-5f97-486e-b5f0-fa1c079e7c06" />

## 🚀 Installation

### Install with the Home Assistant Marketplace / HACS (recommended)

**HA Voice Label Sync is listed in the HACS catalog and can be discovered through the Home Assistant Marketplace where available.** A custom repository is not required for a standard installation.

1. Open **Marketplace / HACS** in Home Assistant and search for **HA Voice Label Sync**.
2. Select the latest **published stable** release (see [GitHub Releases](https://github.com/flimo44/ha-voice-label-sync/releases)); HACS pre-release selection is only needed if you intentionally want a beta.
3. Restart Home Assistant.
4. Go to **Settings → Devices & services → Add integration**.
5. Search for **HA Voice Label Sync**, add it and configure its options.
6. Open **HA Voice Label Sync** in the sidebar. If the panel still shows an older interface after a manual update, confirm Home Assistant was restarted: its JavaScript asset fingerprint is computed when the integration initializes.

**Requirements**

- Home Assistant **2025.7.0 or later** (as declared in `hacs.json`; compatibility with every release has not been individually verified)
- An existing and working [Google Assistant integration](https://www.home-assistant.io/integrations/google_assistant/#manual-setup) for actual Google Home exposure

### Manual installation

Download the desired [GitHub release](https://github.com/flimo44/ha-voice-label-sync/releases). For ZIP-based releases, extract `ha_voice_label_sync.zip` and ensure the integration files end up in `/config/custom_components/ha_voice_label_sync/`. Restart Home Assistant, then add the integration under **Devices & services**. Its Python core dependency is specified in `manifest.json`.

## ⚙️ Google Assistant configuration

HVLS generates a separate entity configuration YAML file. The default production output is:

```text
/config/google_assistant_entities.yaml
```

Include it in your **existing** `configuration.yaml` Google Assistant setup:

```yaml
google_assistant:
  project_id: YOUR_PROJECT_ID
  service_account: !include google_key.json
  report_state: true
  expose_by_default: false
  # secure_devices_pin: !secret google_secure_pin
  entity_config: !include google_assistant_entities.yaml
```

This is an example: retain your actual project settings, credentials and other Google Assistant options. HVLS does not create `google_key.json` or configure Google Cloud.

`secure_devices_pin` is optional: it is the code you say to Google to unlock a lock, disarm an alarm or open a door, garage or gate cover (locking or closing needs no code). It is one code for all these devices and is not part of the HVLS entity file. Keep it in `secrets.yaml`, in quotes so that a leading zero is kept (`google_secure_pin: "0123"`), and choose a code you do not use elsewhere since it is spoken aloud.

> [!IMPORTANT]
> Applying a generated `entity_config` file does **not**, by itself, guarantee that Google Home has received the new device list. Reload the Google Assistant integration if available in your installation (or restart Home Assistant), then request a Google device sync if necessary. HVLS does not yet automate this end-to-end.

## 🧭 Recommended workflow: Select → Review → Apply

```text
🏷️ Select eligible entities with the HVLS label in HA or Entity Management
                   ↓
🔄 Refresh or generate the Preview from live HA registries
                   ↓
🚨 Statistics highlights pending differences, if any
                   ↓
🔍 Open Preview and review additions, removals and changes
                   ↓
✅ Explicitly confirm Apply Preview
                   ↓
💾 Back up production (when enabled) and write atomically
                   ↓
🔄 Reload Google Assistant or restart HA, then sync Google Home if needed
```

### Backup history and safe restore

The **Backups** tab lists snapshots stored in a `.hvls_backups` directory beside the configured production YAML. Selecting a backup and choosing to restore it opens a **restore plan** in the Preview tab. Nothing is written until you apply it: neither the YAML nor Home Assistant labels change while you review.

The plan opens on the **recommended restoration**, computed by HVLS:

- the result follows the backup;
- entities that can no longer be regenerated are left out;
- entities renamed or moved in Home Assistant since the backup are restored with their current name and room.

A summary shows how many backup entities are restored (for example **25 / 40**), how many entities will be exposed after restoration, how many are added, already exposed, or will no longer be exposed. Each entity then appears in exactly one of three columns; the ⓘ button beside each title explains it:

| Column | Content | Possible actions |
| --- | --- | --- |
| **Not restored** | Backup entities that will not be brought back. Entities marked **impossible** no longer exist, are no longer eligible, are not exposed in the backup or have options HVLS does not generate (such as aliases). Others were left out by you. | **Restore →** when the entity can be restored |
| **Name or room changed** | Entities renamed or moved in Home Assistant since the backup, shown as *backup value → current value*. They are restored with today's name and room. | **← Withdraw** |
| **Result for Google** | Exactly what will be written: **added**, **already exposed**, **current name/room**, and in red the entities **exposed today but absent from the backup**, which will be removed. | **Don't restore**, **Keep** / **Withdraw**, and **Keep all** / **Remove all** for entities absent from the backup |

If another restoration or label proposal is already pending, HVLS asks before replacing it; answering no changes nothing. By default the result is the backup's result. If the backup is incomplete, keep the entities exposed today that it does not contain, one by one or with **Keep all**. **↺ Back to the recommendation** resets your choices. The underlying HA label operations remain available under **Technical details**, and the YAML diff stays below the plan.

Restore is administrator-only. Every choice is recalculated by Home Assistant; the browser only proposes it. At **Apply**, HVLS re-checks the backup and production SHA-256 fingerprints, current ownership and your exact choices. The final confirmation summarises the result and lists the entities removed, restored with current values and not restored. A current production file is always backed up before replacement; if the file is missing, there is no current file to back up, and existing backups are preserved. HVLS then updates the HVLS labels, verifies that they reproduce the restored YAML and protects incomplete restore operations. After restoration, reload Google Assistant or restart Home Assistant and sync devices if necessary.

The panel offers the following actions plus a **Settings** shortcut:

| Action | What it does |
| --- | --- |
| **Generate Preview** | Regenerates `/config/.hvls/preview.yaml` using the current HA registries, then refreshes the panel. Does not write the production file. |
| **Refresh** | Reloads the live HA entity catalog, regenerates Preview YAML and refreshes statistics and differences. Does **not** apply to production. |
| **Copy YAML** | Copies the generated Preview content. |
| **Apply Preview** | Requests confirmation, checks the reviewed Preview and production SHA-256 fingerprints, then writes to the configured production path, with a backup when enabled. |
| **Backups** | Lists backups and opens a reviewed restore plan (recommended by default, adjustable entity by entity), then safely restores with explicit confirmation. |
| **Settings** | Opens the Home Assistant integration details/configuration page. |

The panel displays entity counts, expandable breakdowns by domain and area, excluded-domain diagnostics and a Preview/Production comparison. Entity names open HA's native More Info dialog; in Statistics, the **HVLS** checkbox allows quick removal with confirmation. A warning highlights unapplied changes and links to Preview. **Apply Preview** remains an explicit, separate production action.

> [!WARNING]
> **Apply Preview and Restore can change the configured production YAML; reviewed restoration can also update HVLS entity labels.** Review the Preview or restore plan before confirming. HACS rollback restores integration code, **not** generated YAML or HA labels. Ordinary automatic backups are optional; a restore of an existing production file creates a safety backup. When the file is missing, existing backups are preserved and a new safety copy cannot be made. With the default output directory, backups are under `/config/.hvls_backups/`.

### Native Home Assistant actions

The legacy **Generate configuration** and **Preview configuration** Home Assistant button entities are retired. The legacy `ha_voice_label_sync.generate` service remains registered only to return an explicit error: direct generation is disabled. Use the HVLS panel's **Preview → Apply** workflow for all production changes. Existing automations using the legacy service must be updated.

## 🔍 Check Google Assistant

Open **Settings → Devices & services → HA Voice Label Sync → Configure → Check Google Assistant** for a read-only inspection of the Google Assistant settings detected by HVLS.

The checker reports the presence of `google_assistant:`, `project_id`, `report_state`, `expose_by_default`, the service-account reference, the `entity_config` reference, the referenced file's existence, and potential path mismatches or configuration warnings.

It does **not** read your service-account JSON contents, modify `configuration.yaml`, regenerate entity files, or verify connectivity to Google Cloud.

The integration also provides a separate **HVLS settings** options flow.

## 🧩 Entity eligibility and exclusions

Adding the HVLS label makes an entity a **candidate**, not a guarantee that it will appear in the generated Google Assistant YAML. HVLS applies the selection rules below. These lists describe **HVLS eligibility**, not every entity type that Google Assistant might support independently.

### Domains enabled by the Home Assistant integration

The native integration enables these **25 domains** by default, which are the domains supported by the Home Assistant Google Assistant integration:

| | | |
| --- | --- | --- |
| `alarm_control_panel` | `binary_sensor` | `button` |
| `camera` | `climate` | `cover` |
| `event` | `fan` | `group` |
| `humidifier` | `input_boolean` | `input_button` |
| `input_select` | `lawn_mower` | `light` |
| `lock` | `media_player` | `scene` |
| `script` | `select` | `sensor` |
| `switch` | `vacuum` | `valve` |
| `water_heater` |  |  |

Some of them need care on the Google side: `lock`, `alarm_control_panel` and door, garage or gate covers are *secure devices* that Google Assistant only opens or disarms with `secure_devices_pin`; `camera` needs a camera that supports streaming; `media_player` may not show well in the Google Home app although voice commands work. `button` and `input_button` act like scenes.

> **CLI difference:** The standalone CLI defaults to the same list **except** `sensor` and `binary_sensor` (23 domains). This section otherwise describes the native Home Assistant integration.

### Supported `sensor` device classes

Only `sensor` entities with one of these `device_class` values are selected:

| Device class | Description |
| --- | --- |
| `temperature` | Temperature |
| `humidity` | Humidity |
| `aqi` | Air quality index |
| `carbon_dioxide` | CO₂ |
| `carbon_monoxide` | Carbon monoxide |
| `pm10` | PM10 |
| `pm25` | PM2.5 |
| `volatile_organic_compounds` | Volatile organic compounds |

A sensor with a missing or different device class (for example `power`, `energy`, or a pH measurement without a supported class) is **not selected**, even if it has the HVLS label.

### Supported `binary_sensor` device classes

Only these `binary_sensor` device classes are selected:

| Device class | Description |
| --- | --- |
| `carbon_monoxide` | Carbon monoxide detection |
| `door` | Door |
| `garage_door` | Garage door |
| `lock` | Lock |
| `moisture` | Moisture / water detection |
| `opening` | Opening |
| `smoke` | Smoke detection |
| `window` | Window |

**Example:** A Zigbee2MQTT rain `binary_sensor` configured in Home Assistant as **Show as → Moisture** may become eligible if its effective `device_class` is `moisture`. This does not change the Zigbee device itself.

### Supported `event` device classes

Only `event` entities with the `doorbell` device class are selected: Google Assistant uses them for doorbell notifications. Other events (buttons, motion, etc.) are excluded with `unsupported_device_class`.

### Other reasons an entity may be excluded

An entity is also skipped when it:

- belongs to a domain not enabled in HVLS (`domain_not_enabled`);
- has an unsupported `sensor`, `binary_sensor` or `event` device class (`unsupported_device_class`);
- is disabled (`disabled`) or hidden (`hidden`);
- belongs to the `diagnostic` or `config` entity category (`entity_category`);
- does not carry the selected HVLS label.

The Preview panel shows included-entity counts **by domain and room**. Under **Non-enabled domains**, it groups *labeled* entities excluded because their domain is not enabled; the **Excluded entities** diagnostic lists labeled exclusions and their reasons. Entities without the selected label are not included in these exclusion statistics.

> **Note:** The current Home Assistant integration v1.4.2 requires the separately versioned Python core `ha-voice-label-sync==0.3.9`. Check `manifest.json` and `pyproject.toml` when changing core behavior or eligibility.

## 🏠 Home Assistant integration features

- Native configuration and options flows
- Separate **HVLS settings** and **Check Google Assistant** options
- Live entity, device, area and label registries
- Preview generation and explicit, reviewed Preview → Apply actions (legacy direct generation is disabled)
- WebSocket Preview, diagnostics, reviewed Apply, backup browsing and safe Restore operations
- SHA-256 guards, serialized HVLS workflows, atomic writes, optional ordinary backups and mandatory pre-restore safety copies
- English, French, German, Spanish, Italian and Dutch translations (the interface follows your Home Assistant language; other languages fall back to English)
- Python/JavaScript regression tests and GitHub Actions validation

## 🐍 Python engine and CLI

The project also provides a standalone Python package and CLI for advanced usage. The Python core version and the Home Assistant integration version are **separate**.

```bash
pip install ha-voice-label-sync
hvls --help

hvls \
  --storage /config/.storage \
  --output /config/google_assistant_entities.yaml \
  --label google_assistant
```

The standalone CLI reads registry files in Home Assistant `.storage`. **The native Home Assistant integration uses live/in-memory Home Assistant registries** instead; this migration is already implemented.

## 🎤 Supported voice assistants

| Backend | Status |
| --- | --- |
| Google Assistant | ✅ Supported for configuration generation |
| Amazon Alexa | 🚧 Planned |
| Apple HomeKit | 📋 Planned |

## 🏗️ Architecture

```text
Home Assistant labels / live registries
                 │
                 ▼
      HA Voice Label Sync
                 │
        Preview / diagnostics
                 │
        Review and Apply
                 │
                 ▼
    Generated entity_config YAML
                 │
                 ▼
Official Google Assistant integration
                 │
                 ▼
              Google Home
```

Future backends may share the label-driven workflow. Only Google Assistant YAML generation is currently implemented.

## 🧪 Tests and releases

For v1.4.2, the required checks passed on the fix pull request (#219); the child-device rooms were checked in the Preview of a test Home Assistant instance with an up-to-date Z-Wave JS UI (rooms assigned, no name changes) before release.

For v1.4.1, the release checks passed Python, JavaScript, HACS validation, Hassfest, package checks and the Home Assistant sandbox; the new names were reviewed in the Preview of a production instance (14 name changes, all expected) before release.

For v1.4.0, the release checks passed Python, JavaScript, HACS validation, Hassfest, package checks and the Home Assistant sandbox; the new domains, the doorbell rule, the hidden checkbox and the removal of the migration tools were also checked on isolated and production Home Assistant VMs.

For v1.3.0, the release checks passed Python, JavaScript, HACS validation, Hassfest, package checks and the Home Assistant sandbox; the translated panel and the ineligibility filter were also checked on an isolated Home Assistant VM.

For v1.2.0, the release checks passed Python, JavaScript, HACS validation, Hassfest, package checks and the Home Assistant sandbox. The restore plan was also exercised on an isolated Synology Home Assistant VM with a deliberately divergent backup (missing, ineligible, renamed and moved entities, and entities absent from the backup) before the stable release.

See [GitHub Releases](https://github.com/flimo44/ha-voice-label-sync/releases) for the latest tagged and published version and [CHANGELOG.md](CHANGELOG.md) for details. The v1.0.0 stable release is distinct from the earlier beta.5 pre-release.

## 🧩 Recent interface changes

### v0.3.9 — Panel usability

- Sidebar and page title: **HA Voice Label Sync** (without “Preview”).
- Direct **Settings** button to reach the integration configuration.
- Distinct blue **Generate Preview** and green **Apply Preview** buttons.
- **Non-enabled domains** section below the domain breakdown, counting only labeled candidates omitted because their domains are not enabled.

### v0.3.10 — Frontend cache-busting change

The frontend panel now computes a shortened SHA-256 hash of `hvls-preview-panel.js` at Home Assistant setup time and appends it to the script URL (for example `?v=<hash>`). Changing the JS changes the URL on the next integration setup, reducing the chance of stale browser assets. This behavior is available since the published v0.3.10 release.

> This reduces HTTP caching problems but does not force an already open browser tab to hot-reload its JavaScript. After upgrades, a Home Assistant restart and page reload may still be needed.

### v1.0.0-beta.4 and beta.5 — Recovery and guided workflows

Beta.4 added backup browsing and protected restore, more detailed Preview views and expandable statistics by area. Beta.5 added the pending-Preview alert and quick HVLS checkbox removal from Statistics.

## 🛣️ Roadmap after V1

- **V1 maintenance:** monitor early feedback, installation compatibility and regression reports after the stable release.
- **V2:** guided Google Assistant setup with a step-by-step checklist and verified prerequisites (external DNS/HTTPS, Google Cloud project, service account, Home Assistant and Google Home connection).
- **Under investigation:** safer automation of Google Assistant reload and Google Home device synchronization after Apply; not implemented in V1.

## 📚 Documentation and roadmap

See [ROADMAP.md](ROADMAP.md) for future milestones and the [`docs/`](docs/) directory for additional documentation.

## ☕ Support the project

HVLS is free and open source. If you find it useful and would like to support its continued development and maintenance, you can [buy me a coffee](https://buymeacoffee.com/plebonhommx). Contributions are entirely optional and are always appreciated!

## 🤝 Contributing

Bug reports, feature requests and pull requests are welcome. Please use [GitHub Issues](https://github.com/flimo44/ha-voice-label-sync/issues).

## 📄 License

See the repository's license file for the applicable terms.

MIT


### Beta.5 changes and migration note

The two legacy HA integration buttons are intentionally removed. The old `ha_voice_label_sync.generate` service now raises an explicit error, so automations referencing it must be reviewed; it no longer writes production YAML without approval. Open the HVLS panel from Home Assistant's sidebar or the **Visit** link in the integration's service-device details. Use **Select → Preview → Apply** for all output changes. The native Preview/Apply flow and safeguards are unchanged. Unapplied UI drafts should be applied or canceled before upgrades, browser reloads or migration; see [issue #170](https://github.com/flimo44/ha-voice-label-sync/issues/170).

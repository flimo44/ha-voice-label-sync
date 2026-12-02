"""Adapt native Home Assistant registries to the HVLS core format."""

from __future__ import annotations

from enum import Enum
from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.helpers import (
    area_registry as ar,
)
from homeassistant.helpers import (
    device_registry as dr,
)
from homeassistant.helpers import (
    entity_registry as er,
)
from homeassistant.helpers import (
    label_registry as lr,
)


def _value(value: Any) -> Any:
    """Convert an enum to its serialized value."""
    return value.value if isinstance(value, Enum) else value


def _device_class(hass: HomeAssistant, entry: Any) -> str | None:
    """Get the effective device class, preferring the current HA state."""
    states = getattr(hass, "states", None)
    state = states.get(entry.entity_id) if states is not None else None

    if state is not None:
        value = state.attributes.get("device_class")
        if value is not None:
            return str(_value(value))

    value = getattr(entry, "device_class", None)
    if value is None:
        value = getattr(entry, "original_device_class", None)

    return str(_value(value)) if value is not None else None


def _text(value: Any) -> str | None:
    """Return a non-empty, stripped string, or None."""
    return (value.strip() or None) if isinstance(value, str) else None


def _display_name(entry: Any, device_entries: dict[str, Any]) -> str | None:
    """Guess the display name from the registries (entity without a state).

    Entities using ``has_entity_name`` store only their own part (for
    example "Temperature") in ``original_name``; Home Assistant prefixes the
    device name. Writing that bare part gave Google several identical names,
    so only that case is prefixed with the device name.

    Every other name is deliberately kept as before, so existing voice names
    do not change: a user-defined registry name is used as typed, and an
    entity without any name keeps the engine's object ID fallback.
    """
    if user_name := _text(getattr(entry, "name", None)):
        return user_name

    original = _text(getattr(entry, "original_name", None))
    if original and getattr(entry, "has_entity_name", False) is True:
        device = device_entries.get(entry.device_id) if entry.device_id else None
        device_name = _text(getattr(device, "name_by_user", None)) or _text(
            getattr(device, "name", None)
        )
        if device_name and not original.startswith(device_name):
            return f"{device_name} {original}"
    return original


def _effective_name(
    hass: HomeAssistant, entry: Any, device_entries: dict[str, Any]
) -> str | None:
    """Return the name Home Assistant shows for the entity.

    The current state's ``friendly_name`` is what Home Assistant itself
    displays: it follows HA's own rules (device name + entity name, a name
    set in the UI, a renamed device...). Only an entity without a state
    (disabled, not loaded yet) falls back to the registry-based guess.
    """
    states = getattr(hass, "states", None)
    state = states.get(entry.entity_id) if states is not None else None
    if state is not None:
        if friendly := _text(state.attributes.get("friendly_name")):
            return friendly
    return _display_name(entry, device_entries)


def _lookup_device(devices: Any, device_id: str) -> Any:
    """Fetch one device by ID, child devices included, or None."""
    async_get = getattr(devices, "async_get", None)
    return async_get(device_id) if callable(async_get) else None


def _device_items(devices: Any, collection: Any) -> list[Any]:
    """Resolve a device collection (mapping, IDs or entries) to entries."""
    if collection is None:
        return []
    if hasattr(collection, "values") and not isinstance(collection, str):
        items = list(collection.values())
    else:
        items = list(collection)
    return [
        _lookup_device(devices, item) if isinstance(item, str) else item
        for item in items
    ]


def _collect_devices(devices: Any, entity_entries: Any) -> dict[str, Any]:
    """Collect regular and child devices (HA 2026.11+) by ID.

    Since HA 2026.11, multi-output modules (for example a Z-Wave Fibaro
    FGS-221) expose one child device per output. These are stored in
    ``child_devices``, not ``devices``; without them their entities lost
    their area.
    """
    device_entries: dict[str, Any] = {}
    for collection in (
        getattr(devices, "devices", None),
        getattr(devices, "child_devices", None),
    ):
        for entry in _device_items(devices, collection):
            if entry is not None:
                device_entries.setdefault(entry.id, entry)

    # Fallback: any device referenced by an entity but missing above.
    for entity in entity_entries:
        device_id = getattr(entity, "device_id", None)
        if device_id and device_id not in device_entries:
            entry = _lookup_device(devices, device_id)
            if entry is not None:
                device_entries[entry.id] = entry

    # Parents of child devices are needed to inherit their area.
    pending = list(device_entries.values())
    while pending:
        parent_id = getattr(pending.pop(), "parent_device_id", None)
        if parent_id and parent_id not in device_entries:
            parent = _lookup_device(devices, parent_id)
            if parent is not None:
                device_entries[parent.id] = parent
                pending.append(parent)

    return device_entries


def _device_area(entry: Any, device_entries: dict[str, Any]) -> str | None:
    """Return the device area, inherited from its parent for child devices.

    Only ``parent_device_id`` is followed: ``via_device_id`` designates a
    gateway (Z-Wave stick, hub), whose area must not leak to its devices.
    """
    seen: set[str] = set()
    while entry is not None and entry.id not in seen:
        if area_id := getattr(entry, "area_id", None):
            return area_id
        seen.add(entry.id)
        parent_id = getattr(entry, "parent_device_id", None)
        entry = device_entries.get(parent_id) if parent_id else None
    return None


def get_live_registries(hass: HomeAssistant) -> dict[str, dict[str, Any]]:
    """Snapshot the four native HA registries for the HVLS engine.

    This function must be called from Home Assistant's event loop.
    """
    entities = er.async_get(hass)
    devices = dr.async_get(hass)
    areas = ar.async_get(hass)
    labels = lr.async_get(hass)

    device_entries = _collect_devices(devices, entities.entities.values())

    return {
        "entity_registry": {
            "data": {
                "entities": [
                    {
                        "entity_id": entry.entity_id,
                        # Name shown by Home Assistant (see _effective_name).
                        "name": _effective_name(hass, entry, device_entries),
                        "original_name": entry.original_name,
                        "device_id": entry.device_id,
                        "area_id": entry.area_id,
                        "labels": list(entry.labels),
                        "disabled_by": _value(entry.disabled_by),
                        "hidden_by": _value(entry.hidden_by),
                        "entity_category": _value(entry.entity_category),
                        "device_class": _device_class(hass, entry),
                    }
                    for entry in entities.entities.values()
                ]
            }
        },
        "device_registry": {
            "data": {
                "devices": [
                    {
                        "id": entry.id,
                        "area_id": _device_area(entry, device_entries),
                    }
                    for entry in device_entries.values()
                ]
            }
        },
        "area_registry": {
            "data": {
                "areas": [
                    {
                        "area_id": entry.id,
                        "name": entry.name,
                    }
                    for entry in areas.areas.values()
                ]
            }
        },
        "label_registry": {
            "data": {
                "labels": [
                    {
                        "label_id": entry.label_id,
                        "name": entry.name,
                    }
                    for entry in labels.labels.values()
                ]
            }
        },
    }

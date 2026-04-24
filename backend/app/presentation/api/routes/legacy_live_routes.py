from fastapi import APIRouter, Depends

from app.infrastructure.di.container import get_container


router = APIRouter(tags=["legacy-live"])


@router.get("/api/spectrum/live")
def get_legacy_live_spectrum() -> dict:
    return {
        "available": False,
        "frequencies_hz": [],
        "power_db": [],
        "message": "Legacy live spectrum endpoint is not available in this backend version.",
    }


@router.get("/api/waterfall/live")
def get_legacy_live_waterfall() -> dict:
    return {
        "available": False,
        "rows": [],
        "timestamps": [],
        "message": "Legacy live waterfall endpoint is not available in this backend version.",
    }


@router.get("/api/device/status")
def get_legacy_device_status() -> dict:
    return {
        "available": False,
        "connected": False,
        "device": None,
        "message": "Legacy device status endpoint is not available in this backend version.",
    }


@router.get("/api/recordings/")
def get_legacy_recordings(container=Depends(get_container)) -> dict:
    captures = container.capture_controller.list_all()
    items = [
        {
            "id": capture["id"],
            "path": capture["cfile_path"],
            "metadata_path": capture["metadata_path"],
            "device_id": capture["emitter_device_id"],
            "session_id": capture["session_id"],
            "center_frequency_hz": capture["center_frequency_hz"],
            "sample_rate_hz": capture["sample_rate_hz"],
            "duration_seconds": capture["duration_seconds"],
        }
        for capture in captures
    ]
    return {"items": items, "count": len(items)}


@router.get("/api/sessions/")
def get_legacy_sessions(container=Depends(get_container)) -> dict:
    captures = container.capture_controller.list_all()
    seen: set[tuple[str, str]] = set()
    sessions: list[dict] = []
    for capture in captures:
        key = (capture["emitter_device_id"], capture["session_id"])
        if key in seen:
            continue
        seen.add(key)
        sessions.append(
            {
                "device_id": capture["emitter_device_id"],
                "session_id": capture["session_id"],
            }
        )
    sessions.sort(key=lambda item: (str(item["device_id"]), str(item["session_id"])))
    return {"items": sessions, "count": len(sessions)}


@router.get("/api/presets/")
def get_legacy_presets() -> dict:
    return {
        "items": [],
        "count": 0,
        "message": "Legacy presets endpoint is not available in this backend version.",
    }

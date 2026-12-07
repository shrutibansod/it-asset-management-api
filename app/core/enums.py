from enum import StrEnum

class AssetStatus(StrEnum):
    AVAILABLE = "AVAILABLE"
    ASSIGNED = "ASSIGNED"
    MAINTENANCE = "MAINTENANCE"
    RETIRED = "RETIRED"

ALLOWED_STATUS_TRANSITIONS: dict[AssetStatus, set[AssetStatus]] = {
    AssetStatus.AVAILABLE: {AssetStatus.AVAILABLE, AssetStatus.MAINTENANCE, AssetStatus.RETIRED},
    AssetStatus.MAINTENANCE: {AssetStatus.AVAILABLE, AssetStatus.MAINTENANCE, AssetStatus.RETIRED},
    AssetStatus.ASSIGNED: {AssetStatus.ASSIGNED},
    AssetStatus.RETIRED: {AssetStatus.RETIRED}
}
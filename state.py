from typing import Annotated, List, TypedDict, Optional, Dict, Any
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from datetime import datetime
from enum import Enum

class DisasterType(Enum):
    FLOOD = "flood"
    FIRE = "fire"
    EARTHQUAKE = "earthquake"
    STORM = "storm"
    HURRICANE = "hurricane"
    TORNADO = "tornado"
    LANDSLIDE = "landslide"

class SeverityLevel(Enum):
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"
    CRITICAL = "critical"
    CATASTROPHIC = "catastrophic"

class ResourceType(Enum):
    MEDICAL = "medical"
    FOOD = "food"
    WATER = "water"
    SHELTER = "shelter"
    RESCUE = "rescue"
    POWER = "power"
    COMMUNICATION = "communication"

class EcoPulseState(TypedDict):
    # Core message flow
    messages: Annotated[List[BaseMessage], add_messages]
    
    # Disaster Analysis
    disaster_type: Optional[DisasterType]
    severity_level: Optional[SeverityLevel]
    affected_coordinates: Optional[Dict[str, float]]  # {"lat": 40.7128, "lng": -74.0060}
    affected_population: Optional[int]
    
    # Agent Outputs
    vision_summary: Optional[str]
    vision_confidence: Optional[float]
    signal_severity: Optional[str]
    historical_matches: Optional[List[Dict[str, Any]]]
    logistics_plan: Optional[Dict[str, Any]]
    logistics_confidence: Optional[float]
    
    # Resource Allocation
    resource_requirements: Optional[Dict[ResourceType, Dict[str, Any]]]
    deployment_timeline: Optional[Dict[str, str]]
    
    # Decision Tracking
    audit_status: str  # "pending", "approved", "rejected"
    decision_rationale: Optional[str]
    confidence_scores: Optional[Dict[str, float]]
    
    # Output Formats
    structured_report: Optional[Dict[str, Any]]
    public_alert: Optional[str]
    
    # Metadata
    session_id: Optional[str]
    timestamp: Optional[str]
    processing_time: Optional[float]
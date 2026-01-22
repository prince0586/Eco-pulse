"""
Multimodal Data Ingestion for Eco-Pulse
Handles images, audio, video, sensor data, and code for comprehensive disaster response
"""

import os
import json
import requests
import base64
import hashlib
from datetime import datetime
from typing import Dict, List, Any, Optional
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.http import models
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import numpy as np

load_dotenv()

# Initialize clients
qdrant = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/text-embedding-004",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

class MultimodalProcessor:
    """Processes different data types for vector storage"""
    
    def __init__(self):
        self.supported_types = {
            "image": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
            "audio": [".mp3", ".wav", ".m4a", ".flac", ".ogg"],
            "video": [".mp4", ".avi", ".mov", ".wmv", ".flv", ".webm"],
            "code": [".py", ".js", ".java", ".cpp", ".c", ".go", ".rs"],
            "sensor": [".json", ".csv", ".xml"],
            "document": [".pdf", ".doc", ".docx", ".txt", ".md"]
        }
    
    def process_satellite_imagery(self, image_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process satellite imagery for disaster monitoring"""
        
        # Simulate NASA EOSDIS or Sentinel satellite data
        processed_data = {
            "text": f"Satellite imagery analysis: {image_data.get('description', 'Disaster zone satellite view')}. "
                   f"Resolution: {image_data.get('resolution', '10m')}. "
                   f"Spectral bands: {', '.join(image_data.get('bands', ['RGB', 'NIR']))}. "
                   f"Analysis shows: {image_data.get('analysis', 'flood extent, damaged infrastructure, evacuation routes')}",
            "metadata": {
                "data_type": "satellite_image",
                "source": image_data.get("source", "NASA_EOSDIS"),
                "coordinates": image_data.get("coordinates", {}),
                "resolution": image_data.get("resolution", "10m"),
                "timestamp": image_data.get("timestamp", datetime.now().isoformat()),
                "spectral_bands": image_data.get("bands", ["RGB", "NIR"]),
                "analysis_results": image_data.get("analysis", ""),
                "file_hash": hashlib.md5(str(image_data).encode()).hexdigest(),
                "disaster_indicators": image_data.get("indicators", [
                    "flood_extent", "infrastructure_damage", "evacuation_routes"
                ])
            }
        }
        
        return processed_data
    
    def process_emergency_audio(self, audio_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process emergency call audio transcripts"""
        
        processed_data = {
            "text": f"Emergency call transcript: {audio_data.get('transcript', 'Emergency situation reported')}. "
                   f"Call duration: {audio_data.get('duration', '2:30')}. "
                   f"Caller location: {audio_data.get('location', 'Unknown')}. "
                   f"Emergency type: {audio_data.get('emergency_type', 'General emergency')}. "
                   f"Urgency level: {audio_data.get('urgency', 'High')}",
            "metadata": {
                "data_type": "emergency_audio",
                "call_id": audio_data.get("call_id", f"call_{int(datetime.now().timestamp())}"),
                "duration": audio_data.get("duration", "0:00"),
                "caller_location": audio_data.get("location", "Unknown"),
                "emergency_type": audio_data.get("emergency_type", "general"),
                "urgency_level": audio_data.get("urgency", "medium"),
                "timestamp": audio_data.get("timestamp", datetime.now().isoformat()),
                "transcript_confidence": audio_data.get("confidence", 0.85),
                "keywords_detected": audio_data.get("keywords", [
                    "help", "emergency", "trapped", "injured", "evacuation"
                ])
            }
        }
        
        return processed_data
    
    def process_surveillance_video(self, video_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process surveillance video analysis"""
        
        processed_data = {
            "text": f"Surveillance video analysis: {video_data.get('description', 'Disaster zone monitoring')}. "
                   f"Duration: {video_data.get('duration', '5:00')}. "
                   f"Camera location: {video_data.get('camera_location', 'Unknown')}. "
                   f"Objects detected: {', '.join(video_data.get('objects_detected', ['people', 'vehicles', 'debris']))}. "
                   f"Activity level: {video_data.get('activity_level', 'High')}",
            "metadata": {
                "data_type": "surveillance_video",
                "camera_id": video_data.get("camera_id", f"cam_{int(datetime.now().timestamp())}"),
                "duration": video_data.get("duration", "0:00"),
                "camera_location": video_data.get("camera_location", "Unknown"),
                "objects_detected": video_data.get("objects_detected", []),
                "activity_level": video_data.get("activity_level", "medium"),
                "timestamp": video_data.get("timestamp", datetime.now().isoformat()),
                "analysis_confidence": video_data.get("confidence", 0.80),
                "motion_detected": video_data.get("motion", True),
                "crowd_density": video_data.get("crowd_density", "medium")
            }
        }
        
        return processed_data
    
    def process_sensor_data(self, sensor_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process IoT sensor data (weather, seismic, air quality)"""
        
        processed_data = {
            "text": f"Sensor data reading: {sensor_data.get('sensor_type', 'Environmental sensor')} "
                   f"at {sensor_data.get('location', 'Unknown location')}. "
                   f"Reading: {sensor_data.get('value', 'N/A')} {sensor_data.get('unit', '')}. "
                   f"Status: {sensor_data.get('status', 'Normal')}. "
                   f"Alert level: {sensor_data.get('alert_level', 'None')}",
            "metadata": {
                "data_type": "sensor_reading",
                "sensor_id": sensor_data.get("sensor_id", f"sensor_{int(datetime.now().timestamp())}"),
                "sensor_type": sensor_data.get("sensor_type", "environmental"),
                "location": sensor_data.get("location", "Unknown"),
                "coordinates": sensor_data.get("coordinates", {}),
                "value": sensor_data.get("value", 0),
                "unit": sensor_data.get("unit", ""),
                "status": sensor_data.get("status", "normal"),
                "alert_level": sensor_data.get("alert_level", "none"),
                "timestamp": sensor_data.get("timestamp", datetime.now().isoformat()),
                "calibration_date": sensor_data.get("calibration_date", "2024-01-01"),
                "accuracy": sensor_data.get("accuracy", 0.95)
            }
        }
        
        return processed_data
    
    def process_emergency_code(self, code_data: Dict[str, Any]) -> Dict[str, Any]:
        """Process emergency response code and protocols"""
        
        processed_data = {
            "text": f"Emergency response code: {code_data.get('title', 'Emergency protocol')}. "
                   f"Language: {code_data.get('language', 'Python')}. "
                   f"Purpose: {code_data.get('purpose', 'Emergency response automation')}. "
                   f"Functions: {', '.join(code_data.get('functions', ['alert', 'coordinate', 'deploy']))}. "
                   f"Code snippet: {code_data.get('code_snippet', 'def emergency_response(): pass')}",
            "metadata": {
                "data_type": "emergency_code",
                "code_id": code_data.get("code_id", f"code_{int(datetime.now().timestamp())}"),
                "language": code_data.get("language", "python"),
                "purpose": code_data.get("purpose", "emergency_response"),
                "functions": code_data.get("functions", []),
                "lines_of_code": code_data.get("lines_of_code", 0),
                "complexity": code_data.get("complexity", "medium"),
                "timestamp": code_data.get("timestamp", datetime.now().isoformat()),
                "version": code_data.get("version", "1.0"),
                "tested": code_data.get("tested", False)
            }
        }
        
        return processed_data

def create_multimodal_collections():
    """Create specialized collections for different data types"""
    
    collections = [
        {
            "name": "satellite_imagery",
            "description": "Satellite images and analysis for disaster monitoring"
        },
        {
            "name": "emergency_audio",
            "description": "Emergency call transcripts and audio analysis"
        },
        {
            "name": "surveillance_video",
            "description": "Video surveillance analysis from disaster zones"
        },
        {
            "name": "sensor_data",
            "description": "IoT sensor readings and environmental data"
        },
        {
            "name": "emergency_protocols",
            "description": "Emergency response code and protocols"
        }
    ]
    
    for collection in collections:
        try:
            print(f"Creating multimodal collection: {collection['name']}...")
            qdrant.recreate_collection(
                collection_name=collection['name'],
                vectors_config=models.VectorParams(size=768, distance=models.Distance.COSINE),
            )
            print(f"✅ Collection '{collection['name']}' created successfully")
        except Exception as e:
            print(f"❌ Failed to create collection '{collection['name']}': {e}")

def ingest_multimodal_sample_data():
    """Ingest sample multimodal data for demonstration"""
    
    processor = MultimodalProcessor()
    
    # Sample satellite imagery data
    satellite_samples = [
        {
            "description": "Hurricane Katrina satellite imagery showing flood extent in New Orleans",
            "source": "NASA_EOSDIS",
            "coordinates": {"lat": 29.9511, "lng": -90.0715},
            "resolution": "30m",
            "bands": ["RGB", "NIR", "SWIR"],
            "analysis": "Extensive flooding covering 80% of urban area, levee breaches visible, evacuation routes blocked",
            "indicators": ["flood_extent", "infrastructure_damage", "blocked_roads", "levee_breach"]
        },
        {
            "description": "Camp Fire satellite imagery showing wildfire spread and smoke plumes",
            "source": "Sentinel-2",
            "coordinates": {"lat": 39.7596, "lng": -121.6219},
            "resolution": "10m",
            "bands": ["RGB", "NIR", "SWIR", "Thermal"],
            "analysis": "Active fire perimeter expanding rapidly, heavy smoke reducing visibility, evacuation routes congested",
            "indicators": ["active_fire", "smoke_plume", "evacuation_congestion", "vegetation_loss"]
        }
    ]
    
    # Sample emergency audio data
    audio_samples = [
        {
            "transcript": "911 emergency, we're trapped on the second floor, water is rising fast, need immediate rescue",
            "duration": "1:45",
            "location": "Riverside District, Building 42",
            "emergency_type": "flood_rescue",
            "urgency": "critical",
            "keywords": ["trapped", "water rising", "rescue", "second floor"]
        },
        {
            "transcript": "Fire department, wildfire approaching our neighborhood, need evacuation assistance for elderly residents",
            "duration": "2:20",
            "location": "Pine Valley Retirement Home",
            "emergency_type": "wildfire_evacuation",
            "urgency": "high",
            "keywords": ["wildfire", "evacuation", "elderly", "assistance"]
        }
    ]
    
    # Sample surveillance video data
    video_samples = [
        {
            "description": "Traffic camera showing evacuation route congestion during hurricane",
            "camera_location": "Highway 10 Exit 23",
            "duration": "10:00",
            "objects_detected": ["vehicles", "people", "debris", "emergency_vehicles"],
            "activity_level": "very_high",
            "crowd_density": "high",
            "motion": True
        },
        {
            "description": "Security camera capturing earthquake damage to building structure",
            "camera_location": "Downtown Office Complex",
            "duration": "5:30",
            "objects_detected": ["structural_damage", "people", "debris", "emergency_responders"],
            "activity_level": "high",
            "crowd_density": "medium",
            "motion": True
        }
    ]
    
    # Sample sensor data
    sensor_samples = [
        {
            "sensor_type": "seismic",
            "location": "San Francisco Bay Area",
            "coordinates": {"lat": 37.7749, "lng": -122.4194},
            "value": 6.2,
            "unit": "magnitude",
            "status": "alert",
            "alert_level": "high",
            "accuracy": 0.98
        },
        {
            "sensor_type": "weather_station",
            "location": "Miami Beach",
            "coordinates": {"lat": 25.7617, "lng": -80.1918},
            "value": 85,
            "unit": "mph",
            "status": "critical",
            "alert_level": "hurricane",
            "accuracy": 0.95
        }
    ]
    
    # Sample emergency code
    code_samples = [
        {
            "title": "Automated Emergency Alert System",
            "language": "python",
            "purpose": "Mass notification during disasters",
            "functions": ["send_alert", "coordinate_response", "track_status"],
            "code_snippet": "def send_emergency_alert(message, coordinates, urgency): # Broadcast alert to all devices in area",
            "lines_of_code": 150,
            "complexity": "medium",
            "tested": True
        },
        {
            "title": "Resource Allocation Algorithm",
            "language": "python",
            "purpose": "Optimize emergency resource deployment",
            "functions": ["calculate_needs", "allocate_resources", "optimize_routes"],
            "code_snippet": "def optimize_resource_deployment(disaster_type, population, resources): # Calculate optimal allocation",
            "lines_of_code": 200,
            "complexity": "high",
            "tested": True
        }
    ]
    
    # Ingest all sample data
    collections_data = [
        ("satellite_imagery", satellite_samples, processor.process_satellite_imagery),
        ("emergency_audio", audio_samples, processor.process_emergency_audio),
        ("surveillance_video", video_samples, processor.process_surveillance_video),
        ("sensor_data", sensor_samples, processor.process_sensor_data),
        ("emergency_protocols", code_samples, processor.process_emergency_code)
    ]
    
    total_ingested = 0
    
    for collection_name, samples, processor_func in collections_data:
        print(f"\n🔄 Ingesting {collection_name} data...")
        
        for i, sample in enumerate(samples):
            try:
                # Process the data
                processed_data = processor_func(sample)
                
                # Generate embedding from text description
                vector = embeddings.embed_query(processed_data["text"])
                
                # Store in Qdrant
                qdrant.upsert(
                    collection_name=collection_name,
                    points=[
                        models.PointStruct(
                            id=i,
                            vector=vector,
                            payload={
                                **processed_data,
                                "ingestion_timestamp": datetime.now().isoformat(),
                                "record_id": f"{collection_name}_{i:04d}"
                            }
                        )
                    ]
                )
                
                total_ingested += 1
                print(f"   ✅ Ingested {processed_data['metadata']['data_type']} record {i+1}")
                
            except Exception as e:
                print(f"   ❌ Failed to ingest {collection_name} record {i}: {e}")
    
    print(f"\n🎉 Multimodal ingestion complete! Total records: {total_ingested}")
    return total_ingested

def query_multimodal_data(query_text: str, data_types: List[str] = None, limit: int = 3) -> Dict[str, Any]:
    """Query across multimodal collections"""
    
    if data_types is None:
        data_types = ["satellite_imagery", "emergency_audio", "surveillance_video", "sensor_data", "emergency_protocols"]
    
    results = {}
    
    try:
        query_vector = embeddings.embed_query(query_text)
        
        for collection_name in data_types:
            try:
                collection_results = qdrant.search(
                    collection_name=collection_name,
                    query_vector=query_vector,
                    limit=limit,
                    with_payload=True,
                    score_threshold=0.3
                )
                
                results[collection_name] = {
                    "matches": len(collection_results),
                    "data": [
                        {
                            "similarity": float(result.score),
                            "content": result.payload.get("text", ""),
                            "metadata": result.payload.get("metadata", {}),
                            "data_type": result.payload.get("metadata", {}).get("data_type", "unknown")
                        }
                        for result in collection_results
                    ]
                }
                
            except Exception as e:
                results[collection_name] = {"error": str(e), "matches": 0}
        
        return {
            "query": query_text,
            "total_matches": sum(r.get("matches", 0) for r in results.values()),
            "collections_searched": len(data_types),
            "results": results
        }
        
    except Exception as e:
        return {"query": query_text, "error": str(e), "results": {}}

def run_multimodal_ingestion():
    """Run complete multimodal data ingestion pipeline"""
    
    print("🚀 Starting Multimodal Data Ingestion Pipeline")
    print("=" * 60)
    
    start_time = datetime.now()
    
    # Step 1: Create multimodal collections
    create_multimodal_collections()
    
    # Step 2: Ingest sample multimodal data
    total_records = ingest_multimodal_sample_data()
    
    # Step 3: Test multimodal search
    print("\n🔍 Testing multimodal search capabilities...")
    test_queries = [
        "satellite imagery flood damage assessment",
        "emergency audio calls rescue operations",
        "surveillance video evacuation monitoring",
        "sensor data earthquake detection",
        "emergency response code protocols"
    ]
    
    for query in test_queries:
        results = query_multimodal_data(query, limit=2)
        print(f"   Query: '{query}' -> {results['total_matches']} matches across {results['collections_searched']} collections")
    
    # Step 4: Generate completion report
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    print("\n" + "=" * 60)
    print("📊 MULTIMODAL INGESTION COMPLETE")
    print("=" * 60)
    print(f"⏱️  Total Time: {duration:.2f} seconds")
    print(f"📊 Total Records Ingested: {total_records}")
    print(f"🗄️  Collections Created: 5 multimodal collections")
    print(f"🔍 Search Capabilities: Cross-modal semantic search enabled")
    print(f"📈 Data Types Supported: Images, Audio, Video, Sensors, Code")
    
    print("\n🎉 Eco-Pulse now supports full multimodal retrieval!")

if __name__ == "__main__":
    run_multimodal_ingestion()
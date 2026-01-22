import os
import json
import requests
from datetime import datetime
from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.http import models
from langchain_google_genai import GoogleGenerativeAIEmbeddings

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

# Enhanced historical disaster data with real-world examples
ENHANCED_HISTORICAL_DATA = [
    # Floods
    {
        "text": "Hurricane Katrina 2005: Category 5 hurricane caused catastrophic flooding in New Orleans. Levee failures led to 80% of city underwater. Boat and helicopter evacuations were most effective. Coordination between federal, state, and local agencies was critical.",
        "metadata": {
            "disaster_type": "hurricane",
            "year": 2005,
            "location": "New Orleans, Louisiana",
            "severity": "catastrophic",
            "casualties": 1833,
            "lessons_learned": ["Pre-position resources", "Improve communication systems", "Strengthen levee infrastructure"],
            "effective_strategies": ["Helicopter rescues", "Boat evacuations", "Superdome shelter"],
            "coordinates": {"lat": 29.9511, "lng": -90.0715}
        }
    },
    {
        "text": "Queensland Floods 2011: Unprecedented rainfall caused widespread flooding across Queensland, Australia. Early warning systems and community preparedness saved thousands of lives. Sandbagging and evacuation centers were key response strategies.",
        "metadata": {
            "disaster_type": "flood",
            "year": 2011,
            "location": "Queensland, Australia",
            "severity": "high",
            "casualties": 35,
            "lessons_learned": ["Early warning systems crucial", "Community education important", "Infrastructure resilience"],
            "effective_strategies": ["Sandbagging", "Evacuation centers", "Emergency broadcasts"],
            "coordinates": {"lat": -27.4698, "lng": 153.0251}
        }
    },
    
    # Wildfires
    {
        "text": "Camp Fire 2018: California's deadliest wildfire destroyed Paradise town in hours. Rapid evacuation orders and multiple escape routes were critical. Cell tower failures hampered communication. Pre-positioned fire crews and air support were essential.",
        "metadata": {
            "disaster_type": "wildfire",
            "year": 2018,
            "location": "Paradise, California",
            "severity": "catastrophic",
            "casualties": 85,
            "lessons_learned": ["Multiple evacuation routes needed", "Communication redundancy critical", "Vegetation management"],
            "effective_strategies": ["Air tanker drops", "Bulldozer firebreaks", "Mutual aid agreements"],
            "coordinates": {"lat": 39.7596, "lng": -121.6219}
        }
    },
    {
        "text": "Australian Bushfires 2019-2020: Black Summer fires burned 18.6 million hectares. International firefighting assistance and wildlife rescue operations were unprecedented. Smoke evacuation and air quality monitoring became critical public health responses.",
        "metadata": {
            "disaster_type": "wildfire",
            "year": 2020,
            "location": "Australia",
            "severity": "catastrophic",
            "casualties": 34,
            "lessons_learned": ["International cooperation valuable", "Wildlife protection planning", "Air quality monitoring"],
            "effective_strategies": ["International firefighting teams", "Wildlife rescue", "Smoke evacuation centers"],
            "coordinates": {"lat": -35.2809, "lng": 149.1300}
        }
    },
    
    # Earthquakes
    {
        "text": "Haiti Earthquake 2010: Magnitude 7.0 earthquake devastated Port-au-Prince. International search and rescue teams saved thousands. Medical field hospitals and water purification were critical. Coordination challenges highlighted need for unified command.",
        "metadata": {
            "disaster_type": "earthquake",
            "year": 2010,
            "location": "Haiti",
            "severity": "catastrophic",
            "casualties": 316000,
            "lessons_learned": ["International coordination protocols", "Rapid medical response", "Infrastructure assessment"],
            "effective_strategies": ["Search and rescue teams", "Field hospitals", "Water purification"],
            "coordinates": {"lat": 18.5944, "lng": -72.3074}
        }
    },
    {
        "text": "Tohoku Earthquake 2011: Magnitude 9.0 earthquake and tsunami in Japan. Early warning systems provided crucial minutes. Vertical evacuation to higher floors saved lives. Nuclear emergency required specialized response protocols.",
        "metadata": {
            "disaster_type": "earthquake",
            "year": 2011,
            "location": "Japan",
            "severity": "catastrophic",
            "casualties": 19759,
            "lessons_learned": ["Early warning systems effective", "Vertical evacuation strategies", "Nuclear emergency protocols"],
            "effective_strategies": ["Tsunami warning systems", "Vertical evacuation", "International nuclear assistance"],
            "coordinates": {"lat": 38.2975, "lng": 142.3719}
        }
    },
    
    # Hurricanes/Storms
    {
        "text": "Hurricane Maria 2017: Category 4 hurricane devastated Puerto Rico. Complete power grid failure lasted months. Distributed solar power and satellite communications proved resilient. Community-based response networks were vital.",
        "metadata": {
            "disaster_type": "hurricane",
            "year": 2017,
            "location": "Puerto Rico",
            "severity": "catastrophic",
            "casualties": 2975,
            "lessons_learned": ["Grid resilience critical", "Distributed power systems", "Community networks"],
            "effective_strategies": ["Solar microgrids", "Satellite communications", "Community kitchens"],
            "coordinates": {"lat": 18.2208, "lng": -66.5901}
        }
    },
    {
        "text": "Cyclone Idai 2019: Category 4 cyclone hit Mozambique, Zimbabwe, and Malawi. Flooding affected 3 million people. Helicopter rescues and temporary bridges were crucial. International humanitarian response coordinated through UN OCHA.",
        "metadata": {
            "disaster_type": "cyclone",
            "year": 2019,
            "location": "Mozambique",
            "severity": "high",
            "casualties": 1303,
            "lessons_learned": ["Regional coordination important", "Temporary infrastructure solutions", "Humanitarian logistics"],
            "effective_strategies": ["Helicopter rescues", "Temporary bridges", "UN coordination"],
            "coordinates": {"lat": -19.8277, "lng": 34.8755}
        }
    },
    
    # Pandemics (Modern disaster response)
    {
        "text": "COVID-19 Pandemic 2020: Global health emergency required unprecedented coordination. Contact tracing, testing, and vaccination campaigns. Supply chain disruptions highlighted need for strategic reserves. Remote work and digital infrastructure became critical.",
        "metadata": {
            "disaster_type": "pandemic",
            "year": 2020,
            "location": "Global",
            "severity": "catastrophic",
            "casualties": 7000000,
            "lessons_learned": ["Strategic reserves essential", "Digital infrastructure critical", "Global coordination needed"],
            "effective_strategies": ["Contact tracing", "Mass testing", "Vaccination campaigns"],
            "coordinates": {"lat": 0, "lng": 0}
        }
    },
    
    # Technological Disasters
    {
        "text": "Texas Winter Storm 2021: Extreme cold caused power grid failure affecting 4.5 million. Warming centers and welfare checks saved lives. Mutual aid and community support networks were crucial. Infrastructure winterization became priority.",
        "metadata": {
            "disaster_type": "winter_storm",
            "year": 2021,
            "location": "Texas, USA",
            "severity": "high",
            "casualties": 246,
            "lessons_learned": ["Infrastructure resilience", "Community networks vital", "Emergency heating"],
            "effective_strategies": ["Warming centers", "Welfare checks", "Mutual aid networks"],
            "coordinates": {"lat": 31.9686, "lng": -99.9018}
        }
    }
]

def get_usgs_earthquake_data():
    """Fetch recent earthquake data from USGS API (free tier)."""
    try:
        # Get significant earthquakes from the past 30 days
        url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_month.geojson"
        response = requests.get(url, timeout=10)
        data = response.json()
        
        earthquake_records = []
        for feature in data.get('features', [])[:5]:  # Limit to 5 recent events
            props = feature.get('properties', {})
            coords = feature.get('geometry', {}).get('coordinates', [0, 0, 0])
            
            earthquake_records.append({
                "text": f"Recent Earthquake: Magnitude {props.get('mag', 'Unknown')} earthquake near {props.get('place', 'Unknown location')}. Depth: {coords[2] if len(coords) > 2 else 'Unknown'}km. {props.get('title', '')}",
                "metadata": {
                    "disaster_type": "earthquake",
                    "magnitude": props.get('mag'),
                    "location": props.get('place'),
                    "depth": coords[2] if len(coords) > 2 else None,
                    "timestamp": props.get('time'),
                    "coordinates": {"lat": coords[1], "lng": coords[0]} if len(coords) >= 2 else None,
                    "source": "USGS",
                    "url": props.get('url')
                }
            })
        
        return earthquake_records
    except Exception as e:
        print(f"Failed to fetch USGS data: {e}")
        return []

def get_weather_disasters():
    """Generate weather-based disaster scenarios using OpenWeatherMap data."""
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        return []
    
    # Major cities to check for severe weather
    cities = [
        {"name": "Miami", "lat": 25.7617, "lng": -80.1918},
        {"name": "Los Angeles", "lat": 34.0522, "lng": -118.2437},
        {"name": "New York", "lat": 40.7128, "lng": -74.0060},
        {"name": "Houston", "lat": 29.7604, "lng": -95.3698},
        {"name": "Phoenix", "lat": 33.4484, "lng": -112.0740}
    ]
    
    weather_records = []
    
    for city in cities:
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?lat={city['lat']}&lon={city['lng']}&appid={api_key}&units=metric"
            response = requests.get(url, timeout=5)
            data = response.json()
            
            # Check for severe weather conditions
            weather = data.get('weather', [{}])[0]
            main = data.get('main', {})
            wind = data.get('wind', {})
            
            conditions = []
            if main.get('temp', 0) > 40:  # Extreme heat
                conditions.append("extreme heat warning")
            if main.get('temp', 0) < -20:  # Extreme cold
                conditions.append("extreme cold warning")
            if wind.get('speed', 0) > 15:  # High winds
                conditions.append("high wind advisory")
            if main.get('humidity', 0) < 20:  # Fire risk
                conditions.append("fire weather watch")
            
            if conditions:
                weather_records.append({
                    "text": f"Current Weather Alert for {city['name']}: {', '.join(conditions)}. Temperature: {main.get('temp', 'N/A')}°C, Wind: {wind.get('speed', 'N/A')} m/s, Conditions: {weather.get('description', 'N/A')}",
                    "metadata": {
                        "disaster_type": "weather_alert",
                        "location": city['name'],
                        "temperature": main.get('temp'),
                        "wind_speed": wind.get('speed'),
                        "conditions": conditions,
                        "coordinates": {"lat": city['lat'], "lng": city['lng']},
                        "source": "OpenWeatherMap",
                        "timestamp": datetime.now().isoformat()
                    }
                })
        
        except Exception as e:
            print(f"Failed to fetch weather for {city['name']}: {e}")
    
    return weather_records

def create_collections():
    """Create enhanced Qdrant collections for different data types."""
    collections = [
        {
            "name": "disaster_memory",
            "description": "Historical disaster response data"
        },
        {
            "name": "real_time_events",
            "description": "Current events and alerts"
        },
        {
            "name": "lessons_learned",
            "description": "Extracted lessons and best practices"
        }
    ]
    
    for collection in collections:
        try:
            print(f"Creating collection: {collection['name']}...")
            qdrant.recreate_collection(
                collection_name=collection['name'],
                vectors_config=models.VectorParams(size=768, distance=models.Distance.COSINE),
            )
            print(f"✅ Collection '{collection['name']}' created successfully")
        except Exception as e:
            print(f"❌ Failed to create collection '{collection['name']}': {e}")

def ingest_enhanced_data():
    """Ingest enhanced historical data with real-world examples."""
    print("🔄 Ingesting enhanced historical disaster data...")
    
    # Combine all data sources
    all_data = ENHANCED_HISTORICAL_DATA.copy()
    
    # Add real-time earthquake data
    earthquake_data = get_usgs_earthquake_data()
    all_data.extend(earthquake_data)
    print(f"📡 Added {len(earthquake_data)} recent earthquake records")
    
    # Add weather alerts
    weather_data = get_weather_disasters()
    all_data.extend(weather_data)
    print(f"🌤️  Added {len(weather_data)} weather alert records")
    
    # Ingest into main collection
    print(f"📚 Ingesting {len(all_data)} total records...")
    
    for i, item in enumerate(all_data):
        try:
            # Generate embedding
            vector = embeddings.embed_query(item["text"])
            
            # Add to main disaster memory collection
            qdrant.upsert(
                collection_name="disaster_memory",
                points=[
                    models.PointStruct(
                        id=i,
                        vector=vector,
                        payload={
                            **item,
                            "ingestion_timestamp": datetime.now().isoformat(),
                            "record_id": f"disaster_{i:04d}"
                        }
                    )
                ]
            )
            
            # Also add to real-time events if it's current data
            if item["metadata"].get("source") in ["USGS", "OpenWeatherMap"]:
                qdrant.upsert(
                    collection_name="real_time_events",
                    points=[
                        models.PointStruct(
                            id=i,
                            vector=vector,
                            payload={
                                **item,
                                "ingestion_timestamp": datetime.now().isoformat(),
                                "record_id": f"realtime_{i:04d}"
                            }
                        )
                    ]
                )
            
        except Exception as e:
            print(f"❌ Failed to ingest record {i}: {e}")
    
    print("✅ Enhanced data ingestion complete!")

def extract_lessons_learned():
    """Extract and index lessons learned from historical data."""
    print("🧠 Extracting lessons learned...")
    
    lessons_data = []
    for i, item in enumerate(ENHANCED_HISTORICAL_DATA):
        metadata = item.get("metadata", {})
        lessons = metadata.get("lessons_learned", [])
        strategies = metadata.get("effective_strategies", [])
        
        if lessons or strategies:
            lesson_text = f"Lessons from {metadata.get('location', 'Unknown')} {metadata.get('disaster_type', 'disaster')} ({metadata.get('year', 'Unknown')}): "
            lesson_text += f"Key lessons: {'; '.join(lessons)}. "
            lesson_text += f"Effective strategies: {'; '.join(strategies)}."
            
            lessons_data.append({
                "text": lesson_text,
                "metadata": {
                    **metadata,
                    "data_type": "lessons_learned",
                    "lesson_count": len(lessons),
                    "strategy_count": len(strategies)
                }
            })
    
    # Ingest lessons into dedicated collection
    for i, lesson in enumerate(lessons_data):
        try:
            vector = embeddings.embed_query(lesson["text"])
            qdrant.upsert(
                collection_name="lessons_learned",
                points=[
                    models.PointStruct(
                        id=i,
                        vector=vector,
                        payload={
                            **lesson,
                            "ingestion_timestamp": datetime.now().isoformat(),
                            "record_id": f"lesson_{i:04d}"
                        }
                    )
                ]
            )
        except Exception as e:
            print(f"❌ Failed to ingest lesson {i}: {e}")
    
    print(f"✅ Extracted and indexed {len(lessons_data)} lessons learned!")

def run_full_ingestion():
    """Run complete data ingestion pipeline."""
    print("🚀 Starting Enhanced Eco-Pulse Data Ingestion Pipeline")
    print("=" * 60)
    
    start_time = datetime.now()
    
    # Step 1: Create collections
    create_collections()
    
    # Step 2: Ingest enhanced historical data
    ingest_enhanced_data()
    
    # Step 3: Extract lessons learned
    extract_lessons_learned()
    
    # Step 4: Generate ingestion report
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    print("\n" + "=" * 60)
    print("📊 INGESTION COMPLETE")
    print("=" * 60)
    print(f"⏱️  Total Time: {duration:.2f} seconds")
    print(f"📚 Historical Records: {len(ENHANCED_HISTORICAL_DATA)}")
    print(f"📡 Real-time Records: Variable (USGS + Weather)")
    print(f"🧠 Lessons Learned: Extracted from historical data")
    print(f"🗄️  Collections Created: 3 (disaster_memory, real_time_events, lessons_learned)")
    
    # Test search functionality
    print("\n🔍 Testing search functionality...")
    try:
        test_query = "flood evacuation strategies"
        test_vector = embeddings.embed_query(test_query)
        results = qdrant.search(
            collection_name="disaster_memory",
            query_vector=test_vector,
            limit=3
        )
        print(f"✅ Search test successful: Found {len(results)} relevant records")
        for i, result in enumerate(results):
            print(f"   {i+1}. Similarity: {result.score:.3f} - {result.payload.get('metadata', {}).get('location', 'Unknown')}")
    except Exception as e:
        print(f"❌ Search test failed: {e}")
    
    print("\n🎉 Eco-Pulse memory system is now enhanced and ready!")

if __name__ == "__main__":
    run_full_ingestion()
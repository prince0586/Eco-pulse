"""
Enhanced Database Module with Multimodal Query Support
Provides comprehensive search across text, images, audio, video, sensor data, and code
"""

from qdrant_client import models
from config import qdrant
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os
import time
from datetime import datetime
from typing import Dict, List, Any, Optional
from dotenv import load_dotenv

load_dotenv()

# Initialize embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/text-embedding-004",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

def query_historical_memory(query_text: str, collection: str = "disaster_memory", limit: int = 5) -> Dict[str, Any]:
    """Enhanced vector search with detailed retrieval tracking and evidence grounding."""
    try:
        start_time = time.time()
        query_vector = embeddings.embed_query(query_text)
        
        results = qdrant.query_points(
            collection_name=collection,
            query=query_vector,
            limit=limit,
            with_payload=True,
            score_threshold=0.3  # Only return relevant matches
        ).points
        
        retrieval_info = {
            "query": query_text,
            "collection": collection,
            "retrieval_time": time.time() - start_time,
            "results_count": len(results),
            "matches": []
        }
        
        for result in results:
            match_info = {
                "similarity_score": float(result.score),
                "content": result.payload.get("text", ""),
                "metadata": result.payload.get("metadata", {}),
                "record_id": result.payload.get("record_id", "unknown"),
                "relevance_level": "high" if result.score > 0.8 else "medium" if result.score > 0.6 else "low",
                "data_type": result.payload.get("metadata", {}).get("data_type", "text"),
                "source": result.payload.get("metadata", {}).get("source", "historical"),
                "timestamp": result.payload.get("metadata", {}).get("timestamp", "unknown")
            }
            retrieval_info["matches"].append(match_info)
        
        return retrieval_info
    
    except Exception as e:
        print(f"Error in vector search: {e}")
        return {"query": query_text, "error": str(e), "matches": []}

def query_multimodal_evidence(query_text: str, data_types: List[str] = None, limit: int = 3) -> Dict[str, Any]:
    """Query across all multimodal collections for comprehensive evidence gathering."""
    
    if data_types is None:
        data_types = [
            "disaster_memory",      # Historical text data
            "lessons_learned",      # Extracted lessons
            "real_time_events",     # Current events
            "satellite_imagery",    # Satellite images
            "emergency_audio",      # Audio transcripts
            "surveillance_video",   # Video analysis
            "sensor_data",         # IoT sensors
            "emergency_protocols"   # Code and protocols
        ]
    
    multimodal_results = {
        "query": query_text,
        "search_timestamp": datetime.now().isoformat(),
        "collections_searched": len(data_types),
        "total_matches": 0,
        "evidence_by_type": {},
        "cross_modal_insights": []
    }
    
    try:
        query_vector = embeddings.embed_query(query_text)
        
        for collection_name in data_types:
            try:
                collection_results = qdrant.query_points(
                    collection_name=collection_name,
                    query=query_vector,
                    limit=limit,
                    with_payload=True,
                    score_threshold=0.3
                ).points
                
                if collection_results:
                    evidence_data = {
                        "collection": collection_name,
                        "matches_found": len(collection_results),
                        "evidence": []
                    }
                    
                    for result in collection_results:
                        evidence_item = {
                            "similarity_score": float(result.score),
                            "content": result.payload.get("text", ""),
                            "metadata": result.payload.get("metadata", {}),
                            "data_type": result.payload.get("metadata", {}).get("data_type", "unknown"),
                            "source": result.payload.get("metadata", {}).get("source", "unknown"),
                            "relevance": "high" if result.score > 0.8 else "medium" if result.score > 0.6 else "low"
                        }
                        evidence_data["evidence"].append(evidence_item)
                    
                    multimodal_results["evidence_by_type"][collection_name] = evidence_data
                    multimodal_results["total_matches"] += len(collection_results)
                
            except Exception as e:
                multimodal_results["evidence_by_type"][collection_name] = {
                    "error": str(e),
                    "matches_found": 0
                }
        
        # Generate cross-modal insights
        multimodal_results["cross_modal_insights"] = generate_cross_modal_insights(multimodal_results)
        
        return multimodal_results
        
    except Exception as e:
        multimodal_results["error"] = str(e)
        return multimodal_results

def generate_cross_modal_insights(multimodal_results: Dict[str, Any]) -> List[str]:
    """Generate insights from cross-modal evidence patterns."""
    
    insights = []
    evidence_types = multimodal_results.get("evidence_by_type", {})
    
    # Check for corroborating evidence across modalities
    if "satellite_imagery" in evidence_types and "sensor_data" in evidence_types:
        if (evidence_types["satellite_imagery"].get("matches_found", 0) > 0 and 
            evidence_types["sensor_data"].get("matches_found", 0) > 0):
            insights.append("Satellite imagery and sensor data provide corroborating evidence")
    
    # Check for historical precedent with current data
    if "disaster_memory" in evidence_types and "real_time_events" in evidence_types:
        if (evidence_types["disaster_memory"].get("matches_found", 0) > 0 and 
            evidence_types["real_time_events"].get("matches_found", 0) > 0):
            insights.append("Historical patterns align with current real-time indicators")
    
    # Check for comprehensive evidence coverage
    modalities_with_evidence = sum(1 for v in evidence_types.values() 
                                 if isinstance(v, dict) and v.get("matches_found", 0) > 0)
    
    if modalities_with_evidence >= 4:
        insights.append("Strong multi-modal evidence base with comprehensive coverage")
    elif modalities_with_evidence >= 2:
        insights.append("Moderate multi-modal evidence supporting analysis")
    else:
        insights.append("Limited evidence base - consider additional data sources")
    
    return insights

def query_with_metadata_filtering(query_text: str, 
                                collection: str = "disaster_memory",
                                filters: Dict[str, Any] = None,
                                limit: int = 5) -> Dict[str, Any]:
    """Query with advanced metadata filtering for precise evidence retrieval."""
    
    try:
        query_vector = embeddings.embed_query(query_text)
        
        # Build filter conditions
        filter_conditions = None
        if filters:
            conditions = []
            
            for key, value in filters.items():
                if isinstance(value, list):
                    # Multiple values - use "should" match any
                    conditions.append(
                        models.FieldCondition(
                            key=f"metadata.{key}",
                            match=models.MatchAny(any=value)
                        )
                    )
                else:
                    # Single value - exact match
                    conditions.append(
                        models.FieldCondition(
                            key=f"metadata.{key}",
                            match=models.MatchValue(value=value)
                        )
                    )
            
            if conditions:
                filter_conditions = models.Filter(must=conditions)
        
        results = qdrant.query_points(
            collection_name=collection,
            query=query_vector,
            query_filter=filter_conditions,
            limit=limit,
            with_payload=True,
            score_threshold=0.3
        ).points
        
        filtered_results = {
            "query": query_text,
            "collection": collection,
            "filters_applied": filters or {},
            "results_count": len(results),
            "matches": []
        }
        
        for result in results:
            match_info = {
                "similarity_score": float(result.score),
                "content": result.payload.get("text", ""),
                "metadata": result.payload.get("metadata", {}),
                "record_id": result.payload.get("record_id", "unknown"),
                "relevance_level": "high" if result.score > 0.8 else "medium" if result.score > 0.6 else "low"
            }
            filtered_results["matches"].append(match_info)
        
        return filtered_results
        
    except Exception as e:
        return {
            "query": query_text,
            "error": str(e),
            "filters_applied": filters or {},
            "matches": []
        }

def get_evidence_summary(query_text: str, comprehensive: bool = True) -> Dict[str, Any]:
    """Get comprehensive evidence summary across all available data sources."""
    
    start_time = time.time()
    
    # Query all relevant collections
    if comprehensive:
        multimodal_evidence = query_multimodal_evidence(query_text, limit=5)
    else:
        # Quick search - just historical and lessons
        multimodal_evidence = query_multimodal_evidence(
            query_text, 
            data_types=["disaster_memory", "lessons_learned"],
            limit=3
        )
    
    # Generate evidence summary
    evidence_summary = {
        "query": query_text,
        "search_duration": time.time() - start_time,
        "comprehensive_search": comprehensive,
        "total_evidence_sources": multimodal_evidence.get("total_matches", 0),
        "evidence_strength": "strong" if multimodal_evidence.get("total_matches", 0) > 10 else 
                           "moderate" if multimodal_evidence.get("total_matches", 0) > 5 else "limited",
        "multimodal_coverage": len([k for k, v in multimodal_evidence.get("evidence_by_type", {}).items() 
                                  if isinstance(v, dict) and v.get("matches_found", 0) > 0]),
        "evidence_by_type": multimodal_evidence.get("evidence_by_type", {}),
        "cross_modal_insights": multimodal_evidence.get("cross_modal_insights", []),
        "recommendation": "High confidence in evidence-based analysis" if multimodal_evidence.get("total_matches", 0) > 10 
                         else "Moderate confidence - consider additional sources" if multimodal_evidence.get("total_matches", 0) > 5
                         else "Low confidence - limited evidence available"
    }
    
    return evidence_summary

# Backward compatibility
def query_historical_memory_legacy(query_text):
    """Legacy function for backward compatibility."""
    results = query_historical_memory(query_text, limit=3)
    return [match for match in results.get("matches", [])]

print("✅ Enhanced database module loaded with multimodal query support")
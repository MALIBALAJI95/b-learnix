from typing import List, Dict, Any, Optional
import time
import logging
from app.services.embedding_service import embedding_service
from app.services.llm_service import llm_service
from app.services.vector_store_service import vector_store_service
from app.models.schemas import ToolRecommendation
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

class RAGService:
    """Retrieval-Augmented Generation service for tool recommendations"""
    
    def __init__(self):
        self.initialized = False
    
    async def initialize(self):
        """Initialize all RAG components"""
        if not self.initialized:
            try:
                logger.info("Initializing RAG Service components...")
                await embedding_service.initialize()
                await llm_service.initialize()
                await vector_store_service.initialize()
                self.initialized = True
                logger.info("✅ RAG Service initialized")
            except Exception as e:
                logger.error(f"❌ Failed to initialize RAG Service: {e}")
                raise
    
    async def process_query(
        self,
        query: str,
        subject: Optional[str] = None,
        grade_level: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Process teacher query and return AI tool recommendations
        """
        if not self.initialized:
            await self.initialize()
        
        start_time = time.time()
        
        try:
            # Step 1: Generate query embedding
            logger.info(f"Processing query: {query}")
            query_embedding = embedding_service.encode(query)
            
            # Step 2: Build search filters
            filters = {}
            if subject:
                filters["subject"] = subject
            if grade_level:
                filters["grade_level"] = grade_level
            
            # Step 3: Search vector store
            logger.info("Searching knowledge base...")
            search_results = await vector_store_service.search(
                query_embedding=query_embedding,
                top_k=5,
                filters=filters if filters else None
            )
            
            if not search_results:
                logger.warning("No tools found for query")
                return {
                    "query": query,
                    "recommendations": [],
                    "processing_time": time.time() - start_time
                }
            
            # Step 4: Build context and generate response
            logger.info(f"Found {len(search_results)} tools, generating recommendations...")
            context_text = self._build_context(search_results)
            rag_prompt = self._build_rag_prompt(query, context_text)
            
            # Generate LLM response
            llm_response = llm_service.generate_response(
                rag_prompt,
                max_tokens=512
            )
            logger.info("LLM response generated")
            
            # Step 5: Structure recommendations
            recommendations = self._build_recommendations(search_results)
            
            processing_time = time.time() - start_time
            
            logger.info(f"✅ Query processed in {processing_time:.2f}s")
            
            return {
                "query": query,
                "recommendations": recommendations,
                "llm_context": llm_response,
                "processing_time": processing_time
            }
        
        except Exception as e:
            logger.error(f"Error processing query: {e}")
            raise
    
    def _build_context(self, search_results: List[Dict[str, Any]]) -> str:
        """Build context string from search results"""
        context_parts = []
        
        for result in search_results:
            payload = result["payload"]
            part = f"""
Tool: {payload.get('name', 'Unknown')}
Description: {payload.get('description', 'N/A')}
URL: {payload.get('url', 'N/A')}
Category: {payload.get('category', 'N/A')}
Tags: {', '.join(payload.get('tags', []))}
Relevance: {result['score']:.2f}
"""
            context_parts.append(part)
        
        return "\n---\n".join(context_parts)
    
    def _build_rag_prompt(self, query: str, context: str) -> str:
        """Build RAG prompt for LLM"""
        prompt = f"""You are an AI assistant helping teachers find the best free AI tools for their classroom.

Available tools:
{context}

Teacher's request: {query}

Based on the available tools, provide a brief, enthusiastic recommendation (2-3 sentences) explaining:
1. Which tool(s) would work best
2. Why it's suitable for this task
3. One key benefit for classroom use

Keep the language simple and teacher-friendly. No technical jargon."""
        
        return prompt
    
    def _build_recommendations(self, search_results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Convert search results to structured recommendations"""
        recommendations = []
        
        for result in search_results:
            payload = result["payload"]
            
            # Extract tool info
            tool_dict = {
                "tool_id": payload.get("tool_id", "unknown"),
                "name": payload.get("name", "Unknown Tool"),
                "description": payload.get("description", ""),
                "category": payload.get("category", "lesson_planning"),
                "url": str(payload.get("url", "https://example.com")),
                "is_free": payload.get("is_free", True),
                "tags": payload.get("tags", [])
            }
            
            # Extract steps
            steps = payload.get("steps", [])
            
            # Extract prompt templates
            prompt_templates = payload.get("prompt_templates", [])
            
            recommendation = {
                "tool": tool_dict,
                "relevance_score": min(max(result["score"], 0.0), 1.0),
                "reason": f"Best match for {payload.get('category', 'your needs')}",
                "steps": steps,
                "prompt_templates": prompt_templates
            }
            
            recommendations.append(recommendation)
        
        return recommendations

# Singleton instance
rag_service = RAGService()
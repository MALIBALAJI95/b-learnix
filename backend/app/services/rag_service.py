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
            lesson_copilot = self._build_lesson_copilot(
                query=query,
                recommendations=recommendations,
                subject=subject,
                grade_level=grade_level,
                llm_response=llm_response
            )
            
            processing_time = time.time() - start_time
            
            logger.info(f"✅ Query processed in {processing_time:.2f}s")
            
            return {
                "query": query,
                "recommendations": recommendations,
                "lesson_copilot": lesson_copilot,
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

    def _build_lesson_copilot(
        self,
        query: str,
        recommendations: List[Dict[str, Any]],
        subject: Optional[str],
        grade_level: Optional[str],
        llm_response: Optional[str]
    ) -> Dict[str, Any]:
        """Build workflow-focused teacher co-pilot output from query + recommended tools."""
        subject_label = subject or "General"
        grade_label = grade_level or "Mixed Levels"

        top_tools = [rec.get("tool", {}).get("name", "AI Tool") for rec in recommendations[:3]]
        primary_tool = top_tools[0] if top_tools else "your selected AI tool"

        summary_text = (
            llm_response.strip()[:280] if llm_response else ""
        )
        if not summary_text:
            summary_text = (
                f"Build a complete {subject_label} lesson flow for {grade_label} using {primary_tool}. "
                "Start with engagement, guide practice with AI support, and close with a quick assessment."
            )

        objectives = [
            f"Students explain key ideas related to: {query}",
            "Students apply concepts through a guided classroom activity",
            "Students demonstrate understanding through a short assessment"
        ]

        activity_ideas = [
            "Think-Pair-Share using an AI-generated scenario",
            "Small-group challenge where students improve an AI draft",
            "Exit ticket with one concept check and one reflection prompt"
        ]

        tool_workflow = []
        for rec in recommendations[:3]:
            tool = rec.get("tool", {})
            tool_name = tool.get("name", "AI Tool")
            category = tool.get("category", "lesson_support")
            worksheet_prompt = (
                f"Create a classroom-ready worksheet for {grade_label} {subject_label} on '{query}'. "
                "Include 5 warm-up questions, 5 guided practice questions, and 1 challenge task with answer key."
            )
            tool_workflow.append({
                "tool_name": tool_name,
                "use_case": f"Use for {category.replace('_', ' ')} in this lesson.",
                "worksheet_prompt": worksheet_prompt
            })

        if not tool_workflow:
            tool_workflow.append({
                "tool_name": primary_tool,
                "use_case": "Use to generate lesson resources and differentiated tasks.",
                "worksheet_prompt": (
                    f"Generate a differentiated worksheet for {grade_label} {subject_label} about '{query}' "
                    "with beginner, standard, and advanced levels."
                )
            })

        return {
            "summary": summary_text,
            "lesson_plan": {
                "title": f"{subject_label} Lesson Co-Pilot Plan",
                "duration": "45 minutes",
                "objectives": objectives,
                "hook": "Start with a real-world question or short AI-generated scenario.",
                "main_activity": (
                    f"Students complete guided practice using {primary_tool} outputs, then discuss and revise in pairs."
                ),
                "closure": "Run a 3-question recap and collect one takeaway from each student.",
                "homework": "Assign a short extension task with one AI-assisted and one independent question."
            },
            "tool_workflow": tool_workflow,
            "activity_ideas": activity_ideas,
            "assessment": {
                "format": "Quick formative check (exit ticket + mini rubric)",
                "instructions": "Assess concept accuracy, explanation clarity, and application in one short response.",
                "success_criteria": [
                    "Correct use of key concept",
                    "Clear reasoning in student response",
                    "Practical application to task"
                ]
            },
            "rubric": {
                "criteria": [
                    {
                        "criterion": "Concept Understanding",
                        "excellent": "Explains concept accurately with strong detail",
                        "proficient": "Explains concept correctly with minor gaps",
                        "developing": "Explanation is incomplete or partly incorrect"
                    },
                    {
                        "criterion": "Application",
                        "excellent": "Applies concept correctly in new context",
                        "proficient": "Applies concept in familiar context",
                        "developing": "Needs guidance to apply concept"
                    },
                    {
                        "criterion": "Communication",
                        "excellent": "Response is clear, organized, and specific",
                        "proficient": "Response is understandable but could be clearer",
                        "developing": "Response lacks clarity or structure"
                    }
                ]
            }
        }

# Singleton instance
rag_service = RAGService()
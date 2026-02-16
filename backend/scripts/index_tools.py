"""
Index AI tools knowledge base into Qdrant vector store
"""
import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.services.embedding_service import embedding_service
from app.services.vector_store_service import vector_store_service
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

# Curated AI Tools Knowledge Base
AI_TOOLS_KB = [
    {
        "tool_id": "canva_edu",
        "name": "Canva (Education Plan)",
        "description": "Free graphic design tool for creating worksheets, presentations, and posters",
        "category": "lesson_planning",
        "url": "https://www.canva.com/education/",
        "documentation_url": "https://www.canva.com/learn/",
        "is_free": True,
        "tags": ["design", "worksheets", "presentations", "graphics"],
        "subject": "all",
        "grade_level": "all",
        "steps": [
            {
                "step_number": 1,
                "instruction": "Go to canva.com and sign up for Education plan (free for teachers)",
                "tips": "Use your school email for verification"
            },
            {
                "step_number": 2,
                "instruction": "Click 'Create a design' and search for a template",
                "tips": "Canva has 1000+ templates ready to use"
            },
            {
                "step_number": 3,
                "instruction": "Customize with your content using drag-and-drop",
                "tips": "Use consistent colors for professional look"
            },
            {
                "step_number": 4,
                "instruction": "Download as PDF or PNG",
                "tips": "Use PNG for digital sharing, PDF for printing"
            }
        ],
        "prompt_templates": [
            {
                "template": "Create a {subject} {type} for {grade_level} students on {topic}",
                "variables": ["subject", "type", "grade_level", "topic"],
                "example": "Create a Science worksheet for middle school students on photosynthesis"
            }
        ]
    },
    {
        "tool_id": "quizizz",
        "name": "Quizizz",
        "description": "Gamified quiz platform for interactive assessments and homework",
        "category": "quiz_creation",
        "url": "https://quizizz.com",
        "is_free": True,
        "tags": ["quiz", "assessment", "gamification", "homework", "real-time"],
        "subject": "all",
        "grade_level": "all",
        "steps": [
            {
                "step_number": 1,
                "instruction": "Create free teacher account at quizizz.com",
                "tips": "Takes less than 2 minutes"
            },
            {
                "step_number": 2,
                "instruction": "Click 'Create quiz' or search existing quizzes",
                "tips": "50+ million public quizzes available"
            },
            {
                "step_number": 3,
                "instruction": "Add or customize questions",
                "tips": "Supports multiple choice, fill-in-the-blank, and more"
            },
            {
                "step_number": 4,
                "instruction": "Share quiz code with students or assign as homework",
                "tips": "Real-time leaderboard keeps students engaged"
            }
        ],
        "prompt_templates": []
    },
    {
        "tool_id": "huggingface",
        "name": "HuggingFace Spaces",
        "description": "Free access to open-source AI models for text generation and more",
        "category": "lesson_planning",
        "url": "https://huggingface.co/spaces",
        "is_free": True,
        "tags": ["AI", "text generation", "lesson content", "free", "open-source"],
        "subject": "all",
        "grade_level": "all",
        "steps": [
            {
                "step_number": 1,
                "instruction": "Go to huggingface.co/spaces",
                "tips": "Search for text generation or writing tools"
            },
            {
                "step_number": 2,
                "instruction": "Click on a model's space to open interface",
                "tips": "Try Mistral-7B or FLAN-T5 for best results"
            },
            {
                "step_number": 3,
                "instruction": "Type your prompt",
                "tips": "Be specific about grade level and topic"
            },
            {
                "step_number": 4,
                "instruction": "Copy and customize generated content",
                "tips": "Always review AI content before using"
            }
        ],
        "prompt_templates": [
            {
                "template": "Generate 5 quiz questions about {topic} for {grade_level}",
                "variables": ["topic", "grade_level"],
                "example": "Generate 5 quiz questions about World War II for Grade 10"
            }
        ]
    },
    {
        "tool_id": "craiyon",
        "name": "Craiyon (AI Image Generator)",
        "description": "Free AI tool to generate images from text descriptions",
        "category": "image_generation",
        "url": "https://www.craiyon.com",
        "is_free": True,
        "tags": ["images", "AI art", "illustrations", "visual aids"],
        "subject": "all",
        "grade_level": "all",
        "steps": [
            {
                "step_number": 1,
                "instruction": "Go to craiyon.com (no signup needed)",
                "tips": "Works in any web browser"
            },
            {
                "step_number": 2,
                "instruction": "Describe the image you need",
                "tips": "Example: 'Solar system diagram for kids, colorful, educational'"
            },
            {
                "step_number": 3,
                "instruction": "Click 'Draw' and wait for generation",
                "tips": "Usually takes 1-2 minutes"
            },
            {
                "step_number": 4,
                "instruction": "Download and use in presentations",
                "tips": "Free to use for educational purposes"
            }
        ],
        "prompt_templates": [
            {
                "template": "{topic} illustration for {grade_level}, simple style, educational",
                "variables": ["topic", "grade_level"],
                "example": "Photosynthesis illustration for elementary, simple style, educational"
            }
        ]
    },
    {
        "tool_id": "google_slides",
        "name": "Google Slides",
        "description": "Free cloud-based presentation tool with collaboration",
        "category": "presentation",
        "url": "https://slides.google.com",
        "is_free": True,
        "tags": ["presentations", "slides", "collaboration", "lesson delivery"],
        "subject": "all",
        "grade_level": "all",
        "steps": [
            {
                "step_number": 1,
                "instruction": "Go to slides.google.com with Google account",
                "tips": "Most teachers have Google account"
            },
            {
                "step_number": 2,
                "instruction": "Create new presentation or use template",
                "tips": "Browse templates for your subject"
            },
            {
                "step_number": 3,
                "instruction": "Add slides, text, images, videos",
                "tips": "Use consistent fonts and colors"
            },
            {
                "step_number": 4,
                "instruction": "Share with students or colleagues",
                "tips": "Enable collaboration for real-time editing"
            }
        ],
        "prompt_templates": []
    }
]

async def main():
    """Index knowledge base"""
    logger.info("=" * 60)
    logger.info("🚀 B-Learnix AI Knowledge Base Indexing")
    logger.info("=" * 60)
    
    try:
        # Initialize services
        logger.info("\n📌 Initializing services...")
        await embedding_service.initialize()
        await vector_store_service.initialize()
        
        # Process tools
        logger.info(f"\n📚 Processing {len(AI_TOOLS_KB)} AI tools...")
        embeddings_list = []
        payloads_list = []
        
        for tool in AI_TOOLS_KB:
            # Create searchable text
            searchable_text = f"""
            {tool['name']}
            {tool['description']}
            {' '.join(tool['tags'])}
            {tool['category']}
            """
            
            # Generate embedding
            embedding = embedding_service.encode(searchable_text)
            embeddings_list.append(embedding)
            payloads_list.append(tool)
            
            logger.info(f"  ✓ {tool['name']}")
        
        # Index documents
        logger.info(f"\n📝 Indexing {len(AI_TOOLS_KB)} tools in Qdrant...")
        await vector_store_service.add_documents(embeddings_list, payloads_list)
        
        logger.info("\n" + "=" * 60)
        logger.info("✅ Knowledge base indexing complete!")
        logger.info(f"   Tools indexed: {len(AI_TOOLS_KB)}")
        logger.info(f"   Vector dimension: {embedding_service.get_dimension()}")
        logger.info("=" * 60)
        
        await vector_store_service.close()
    
    except Exception as e:
        logger.error(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())

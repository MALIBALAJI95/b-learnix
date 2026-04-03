import React, { useState } from 'react';
import { Copy, Check, ExternalLink, BookOpen } from 'lucide-react';
import './ToolsCatalog.css';

const ToolsCatalog = () => {
  const [copiedToolId, setCopiedToolId] = useState(null);
  const [expandedToolId, setExpandedToolId] = useState(null);
  const [searchQuery, setSearchQuery] = useState('');
  const [hoveredToolId, setHoveredToolId] = useState(null);

  const tools = [
    {
      tool_id: "magicschool_ai",
      name: "MagicSchool AI",
      description: "Teacher-focused AI for lesson plans, worksheets, rubrics, differentiation, and classroom-ready materials.",
      category: "lesson_planning",
      url: "https://www.magicschool.ai/",
      documentation_url: "https://www.magicschool.ai/resources",
      is_free: true,
      how_to_use: "1. Sign up with your email\n2. Select lesson planning template\n3. Enter grade level and topic\n4. Copy the generated lesson plan\n5. Customize for your classroom",
      master_prompt: "Create a classroom-ready lesson plan for {grade_level} {subject} on {topic}. Include objectives, warm-up, guided practice, independent practice, differentiation, exit ticket, and a rubric."
    },
    {
      tool_id: "khanmigo",
      name: "Khan Academy (Khanmigo)",
      description: "AI tutor for student guidance, math help, and personalized learning support.",
      category: "student_tutoring",
      url: "https://www.khanacademy.org/khan-labs",
      documentation_url: "https://support.khanacademy.org/hc/en-us/categories/200057214-Khanmigo",
      is_free: false,
      how_to_use: "1. Create a Khan Academy account\n2. Assign Khanmigo as virtual tutor\n3. Students interact with AI for help\n4. Monitor student progress\n5. Review AI feedback and interactions",
      master_prompt: "Act as a patient tutor. Guide a {grade_level} student through {topic} with hints, one question at a time, and a quick understanding check."
    },
    {
      tool_id: "chatgpt",
      name: "ChatGPT",
      description: "Flexible general AI for content creation, explanations, prompt writing, and brainstorming.",
      category: "ai_tools",
      url: "https://chatgpt.com/",
      documentation_url: "https://help.openai.com/",
      is_free: true,
      how_to_use: "1. Go to ChatGPT website\n2. Paste the master prompt\n3. Fill in your specific details\n4. Get instant content\n5. Edit and adapt for your needs",
      master_prompt: "Explain {topic} for {grade_level} learners. Give a clear summary, an example, two common misconceptions, and three follow-up ideas."
    },
    {
      tool_id: "notebooklm",
      name: "NotebookLM",
      description: "Document-based AI for notes, summarization, and source-grounded answers.",
      category: "document_grounding",
      url: "https://notebooklm.google.com/",
      documentation_url: "https://support.google.com/notebooklm/",
      is_free: true,
      how_to_use: "1. Upload your course materials\n2. Ask AI to summarize content\n3. Create study guides\n4. Share with students\n5. Track understanding with Q&A",
      master_prompt: "Summarize these class materials about {topic}. Keep the answer grounded only in the source text and list the key takeaways for {grade_level} students."
    },
    {
      tool_id: "diffit",
      name: "Diffit",
      description: "Instant worksheets and content adaptation for different reading levels.",
      category: "worksheet_generation",
      url: "https://www.diffit.me/",
      documentation_url: "https://help.diffit.me/",
      is_free: true,
      how_to_use: "1. Paste your content or lesson\n2. Select reading level needed\n3. Choose worksheet format\n4. Generate instantly\n5. Download and distribute to students",
      master_prompt: "Adapt this content about {topic} for {grade_level} students at a {reading_level} reading level. Include a worksheet, vocabulary support, and an answer key."
    },
    {
      tool_id: "curipod",
      name: "Curipod",
      description: "Interactive lessons for live classroom engagement and participation.",
      category: "interactive_lessons",
      url: "https://curipod.com/",
      documentation_url: "https://help.curipod.com/",
      is_free: true,
      how_to_use: "1. Create interactive lesson template\n2. Add polls and discussion prompts\n3. Share link with students\n4. Run live in your classroom\n5. See real-time student responses",
      master_prompt: "Create an interactive lesson on {topic} for {grade_level} with live polls, discussion prompts, and an exit question."
    },
    {
      tool_id: "eduaide_ai",
      name: "Eduaide AI",
      description: "Teaching assistant for differentiation, instruction planning, and resource creation.",
      category: "instruction_planning",
      url: "https://www.eduaide.ai/",
      documentation_url: "https://www.eduaide.ai/resources",
      is_free: true,
      how_to_use: "1. Input learning objective\n2. Specify student levels/needs\n3. Select activity type\n4. Generate differentiated plans\n5. Implement in your lessons",
      master_prompt: "Design a differentiated instructional plan for {topic} for {grade_level} students. Include teacher directions, grouping, supports, and extension tasks."
    },
    {
      tool_id: "brisk_teaching",
      name: "Brisk Teaching",
      description: "Chrome extension for Google Docs integration, quick feedback, and classroom support.",
      category: "feedback",
      url: "https://www.briskteaching.com/",
      documentation_url: "https://help.briskteaching.com/",
      is_free: true,
      how_to_use: "1. Install Chrome extension\n2. Open student work in Google Docs\n3. Highlight text for feedback\n4. Get AI suggestions instantly\n5. Provide constructive comments",
      master_prompt: "Give quick feedback on this student work about {topic}. Include one strength, one revision suggestion, and one next step."
    },
    {
      tool_id: "quizizz",
      name: "Quizizz",
      description: "Quizzes, gamification, student engagement, and analytics for fast checks for understanding.",
      category: "quiz_creation",
      url: "https://quizizz.com/",
      documentation_url: "https://support.quizizz.com/",
      is_free: true,
      how_to_use: "1. Create new quiz on platform\n2. Add questions and answers\n3. Enable gamification features\n4. Share link or code with students\n5. Review analytics and progress",
      master_prompt: "Create {number} quiz questions about {topic} for {grade_level} students with answer choices and short explanations."
    },
    {
      tool_id: "formative",
      name: "Formative",
      description: "Real-time assessment, feedback, and progress tracking for classroom checks.",
      category: "feedback",
      url: "https://www.formative.com/",
      documentation_url: "https://help.goformative.com/",
      is_free: true,
      how_to_use: "1. Create formative assessment\n2. Add quick check questions\n3. Share with class in real-time\n4. View responses as they come in\n5. Adjust instruction based on data",
      master_prompt: "Build a real-time formative assessment on {topic} for {grade_level} students with quick checks, feedback, and teacher notes."
    },
    {
      tool_id: "canva_edu",
      name: "Canva for Education",
      description: "Design tool for presentations, visuals, classroom content, and worksheets.",
      category: "presentation",
      url: "https://www.canva.com/education/",
      documentation_url: "https://www.canva.com/help/",
      is_free: true,
      how_to_use: "1. Sign up for Education plan\n2. Browse template library\n3. Customize with your content\n4. Add images and text\n5. Download or share with students",
      master_prompt: "Design a presentation about {topic} for {grade_level} with visual examples, section headers, and key concepts."
    },
    {
      tool_id: "slidesai",
      name: "SlidesAI",
      description: "Text to PPT and auto-slide generation for quick presentation creation.",
      category: "presentation",
      url: "https://www.slidesai.io/",
      documentation_url: "https://help.slidesai.io/",
      is_free: true,
      how_to_use: "1. Install SlidesAI add-on\n2. Open Google Slides\n3. Paste lesson outline\n4. AI generates slides\n5. Review and customize layout",
      master_prompt: "Turn this lesson outline on {topic} into a polished slide deck for {grade_level} with concise bullets and speaker notes."
    },
    {
      tool_id: "grammarly",
      name: "Grammarly",
      description: "Writing improvement, grammar checks, and feedback for clearer teacher and student writing.",
      category: "writing_support",
      url: "https://www.grammarly.com/education",
      documentation_url: "https://support.grammarly.com/",
      is_free: true,
      how_to_use: "1. Install Grammarly extension\n2. Write in any platform\n3. Get real-time corrections\n4. See suggestions explained\n5. Improve writing clarity instantly",
      master_prompt: "Improve this writing for clarity, grammar, and tone. Keep the meaning, suggest stronger phrasing, and explain the edits briefly."
    },
    {
      tool_id: "readtheory",
      name: "ReadTheory",
      description: "Adaptive reading comprehension practice for student reading growth.",
      category: "reading_practice",
      url: "https://readtheory.org/",
      documentation_url: "https://help.readtheory.org/",
      is_free: true,
      how_to_use: "1. Create teacher account\n2. Add your students\n3. Assign reading passages\n4. Monitor individual progress\n5. Use data to target instruction",
      master_prompt: "Create a reading comprehension practice set about {topic} for {grade_level} students with a short passage, questions, and an answer key."
    }
  ];

  const handleCopyPrompt = (tool) => {
    navigator.clipboard.writeText(tool.master_prompt);
    setCopiedToolId(tool.tool_id);
    
    // Auto-close the prompt section after 1.5 seconds
    setTimeout(() => {
      setExpandedToolId(null);
      setCopiedToolId(null);
    }, 1500);
  };

  const toggleExpanded = (toolId) => {
    setExpandedToolId(expandedToolId === toolId ? null : toolId);
  };

  const categoryLabels = {
    lesson_planning: "Lesson Planning",
    student_tutoring: "Student Tutoring",
    ai_tools: "General AI",
    document_grounding: "Document AI",
    worksheet_generation: "Worksheets",
    interactive_lessons: "Interactive Learning",
    instruction_planning: "Instruction Planning",
    feedback: "Feedback & Assessment",
    quiz_creation: "Quiz Generation",
    presentation: "Presentations",
    writing_support: "Writing",
    reading_practice: "Reading"
  };

  // Filter tools based on search query
  const filteredTools = tools.filter((tool) => {
    const query = searchQuery.toLowerCase();
    return (
      tool.name.toLowerCase().includes(query) ||
      tool.description.toLowerCase().includes(query) ||
      categoryLabels[tool.category].toLowerCase().includes(query)
    );
  });

  return (
    <div className="tools-catalog">
      <div className="catalog-header">
        <h1>AI Teaching Tools Catalog</h1>
        <p className="catalog-subtitle">
          Explore our curated library of 15+ AI tools for teachers. Each tool comes with a master prompt ready to copy and use in your classroom.
        </p>
      </div>

      <div className="search-container">
        <input
          type="text"
          className="search-box"
          placeholder="Search tools by name, description, or category... (e.g., lesson planning, quiz, assessment)"
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
        />
        {searchQuery && (
          <span className="search-results-count">
            Showing {filteredTools.length} of {tools.length} tools
          </span>
        )}
      </div>

      <div className="tools-grid">
        {filteredTools.length > 0 ? (
          filteredTools.map((tool) => (
          <div 
            key={tool.tool_id} 
            className={`tool-card ${expandedToolId === tool.tool_id ? 'expanded' : ''}`}
          >
            <div className="tool-header">
              <div className="tool-title-section">
                <div 
                  className="tool-name-wrapper"
                  onMouseEnter={() => setHoveredToolId(tool.tool_id)}
                  onMouseLeave={() => setHoveredToolId(null)}
                >
                  <h3>{tool.name}</h3>
                  {hoveredToolId === tool.tool_id && (
                    <div className="tool-tooltip">
                      <div className="tooltip-title">How to Use:</div>
                      <p className="tooltip-content">{tool.how_to_use.split('\n').map((line, idx) => (
                        <span key={idx}>{line}<br /></span>
                      ))}</p>
                    </div>
                  )}
                </div>
                <span className={`category-badge ${tool.category}`}>
                  {categoryLabels[tool.category]}
                </span>
                {tool.is_free && <span className="free-badge">Free</span>}
              </div>
              <div className="tool-links">
                <a 
                  href={tool.url} 
                  target="_blank" 
                  rel="noopener noreferrer" 
                  className="tool-link"
                  title="Visit tool website"
                >
                  <ExternalLink size={18} />
                </a>
                <a 
                  href={tool.documentation_url} 
                  target="_blank" 
                  rel="noopener noreferrer" 
                  className="tool-link"
                  title="View documentation"
                >
                  <BookOpen size={18} />
                </a>
              </div>
            </div>

            <p className="tool-description">{tool.description}</p>

            <button 
              className="expand-button"
              onClick={() => toggleExpanded(tool.tool_id)}
            >
              {expandedToolId === tool.tool_id ? 'Hide Master Prompt' : 'Show Master Prompt'}
            </button>

            {expandedToolId === tool.tool_id && (
              <div className="prompt-section">
                <div className="prompt-label">Master Prompt:</div>
                <div className="prompt-box">
                  <div className="prompt-text">{tool.master_prompt}</div>
                  <button 
                    className="copy-button"
                    onClick={() => handleCopyPrompt(tool)}
                    title="Copy prompt to clipboard"
                  >
                    {copiedToolId === tool.tool_id ? (
                      <>
                        <Check size={16} />
                        <span>Copied!</span>
                      </>
                    ) : (
                      <>
                        <Copy size={16} />
                        <span>Copy Prompt</span>
                      </>
                    )}
                  </button>
                </div>
              </div>
            )}
          </div>
        ))
        ) : (
          <div className="no-results">
            <p>No tools found matching "{searchQuery}"</p>
            <p className="no-results-hint">Try searching for different keywords or browse all tools by clearing the search.</p>
          </div>
        )
        }
      </div>

      <div className="catalog-footer">
        <h2>How to Use These Tools</h2>
        <ol className="usage-steps">
          <li>Find the tool that matches your teaching need</li>
          <li>Click the tool website link to access it</li>
          <li>Expand the tool card and copy the Master Prompt</li>
          <li>Paste the prompt directly into the tool</li>
          <li>Customize the variables ({'{grade_level}'}, {'{topic}'}, etc.)</li>
          <li>Generate your classroom materials</li>
        </ol>

        <div className="developer-credit">
          <p>Developed by <a href="https://github.com/MALIBALAJI95" target="_blank" rel="noopener noreferrer" className="github-link">Balaji Mali</a></p>
        </div>
      </div>
    </div>
  );
};

export default ToolsCatalog;

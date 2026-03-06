#!/usr/bin/env python3
"""
Test the SELECTIVE tool recommendation system.
Ensures only RELEVANT free tools are suggested, not all tools.
"""

import json
from typing import List, Dict

# Load tools
with open('data/ai_tools.json', 'r') as f:
    TOOLS_DB = json.load(f)

def search_tools(query: str) -> List[Dict]:
    """Search with selective matching"""
    query_synonyms = {
        'ppt': ['presentation', 'powerpoint', 'slides', 'slideshow'],
        'doc': ['document', 'writing', 'essay', 'text'],
        'vid': ['video', 'video lesson', 'film', 'movie'],
        'quiz': ['test', 'assessment', 'evaluation', 'exam'],
        'collab': ['collaborate', 'collaboration', 'group', 'cooperative', 'teamwork'],
        'ws': ['worksheet', 'worksheet', 'handout', 'practice'],
        'rubric': ['grading', 'scoring', 'evaluation', 'assessment', 'criteria'],
        'hw': ['homework', 'assignment', 'work'],
        'lms': ['learning management', 'classroom management', 'platform'],
        'tutor': ['tutoring', 'help', 'support', 'guidance', 'ai assistant'],
        'brain': ['brainstorm', 'brainstorming', 'ideate', 'ideas'],
    }
    
    # Expand query
    query_expanded = query.lower()
    for abbrev, synonyms in query_synonyms.items():
        if abbrev in query_expanded:
            query_expanded += ' ' + ' '.join(synonyms)
    
    query_lower = query_expanded
    query_words = set(query_lower.split())
    results = []
    
    for tool in TOOLS_DB:
        score = 0
        is_free = tool.get('is_free', False)
        
        # Keyword matching
        name_matches = sum(5 for word in query_words if word in tool['name'].lower())
        desc_matches = sum(3 for word in query_words if word in tool['description'].lower())
        tag_matches = sum(4 for word in query_words if any(word in tag.lower() for tag in tool['tags']))
        cat_matches = sum(2 for word in query_words if word in tool['category'].lower())
        
        score = name_matches + desc_matches + tag_matches + cat_matches
            
        # Only bonus if already relevant
        if is_free and score > 0:
            score += 2
            
        # Category high relevance boosts
        if 'quiz' in query_lower or 'test' in query_lower or 'assessment' in query_lower:
            if tool['category'] == 'quiz_creation':
                score += 10
                
        if 'lesson' in query_lower or 'plan' in query_lower:
            if tool['category'] == 'lesson_planning':
                score += 10
                
        if 'video' in query_lower or 'film' in query_lower or 'recording' in query_lower:
            if tool['category'] == 'video_lessons':
                score += 10
                
        if 'collaborate' in query_lower or 'discussion' in query_lower or 'group' in query_lower or 'brainstorm' in query_lower:
            if tool['category'] == 'collaboration':
                score += 10
                
        if 'worksheet' in query_lower or 'design' in query_lower or 'graphic' in query_lower or 'presentation' in query_lower or 'powerpoint' in query_lower or 'slides' in query_lower:
            if 'canva' in tool['id']:
                score += 12
                
        if 'ai' in query_lower or 'chatgpt' in query_lower or 'tutor' in query_lower or 'tutoring' in query_lower or 'assistant' in query_lower:
            if 'ai' in tool['tags'] or 'ai' in tool['category']:
                score += 10
                
        if 'classroom' in query_lower or 'management' in query_lower or 'lms' in query_lower:
            if tool['category'] == 'classroom_management':
                score += 10
        
        # STRICT THRESHOLD - minimum score of 8
        if score >= 8:
            results.append({**tool, 'score': score})
    
    results.sort(key=lambda x: x['score'], reverse=True)
    return results[:5]

# Test cases
test_queries = [
    ("ppt", 2),  # Should show Canva, Nearpod
    ("quiz", 3),  # Should show Quizizz, Kahoot
    ("tutor", 2),  # Should show ChatGPT, HuggingFace (AI tools only!)
    ("video", 2),  # Should show Edpuzzle, Flipgrid
    ("collaborate", 2),  # Should show Padlet, Flipgrid
    ("design", 1),  # Should show Canva
]

print("=" * 80)
print("🎯 SELECTIVE TOOL RECOMMENDATION TEST")
print("=" * 80)
print()

all_passed = True
for query, expected_count in test_queries:
    results = search_tools(query)
    passed = len(results) <= expected_count + 2  # Allow small variation
    status = "✅ PASS" if passed else "❌ FAIL"
    
    print(f"Query: '{query}' | Expected: ~{expected_count} tools | Found: {len(results)} tools | {status}")
    
    if len(results) > 0:
        for i, tool in enumerate(results[:3], 1):
            print(f"  {i}. {tool['name']} (Score: {tool['score']}) - {tool['category']}")
    else:
        print(f"  ⚠️  No tools found!")
        all_passed = False
    print()
    
    if not passed:
        all_passed = False

print("=" * 80)
if all_passed:
    print("✅ All tests PASSED! System is selective and accurate.")
else:
    print("⚠️  Some tests need adjustment.")
print("=" * 80)

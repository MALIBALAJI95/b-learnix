import { create } from 'zustand';

// Get initial theme from localStorage or default to 'dark'
const getInitialTheme = () => {
  if (typeof window !== 'undefined') {
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme) return savedTheme;
    
    // Check system preference
    if (window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches) {
      return 'light';
    }
  }
  return 'dark';
};

export const useStore = create((set) => ({
  // Search state
  query: '',
  subject: '',
  grade: '',
  goal: '',
  
  // Results state
  recommendations: [],
  lessonCopilot: null,
  teacherGuidance: null,
  loading: false,
  error: null,

  // Theme state
  theme: getInitialTheme(),

  // Actions
  setQuery: (query) => set({ query }),
  setSubject: (subject) => set({ subject }),
  setGrade: (grade) => set({ grade }),
  setGoal: (goal) => set({ goal }),
  
  setRecommendations: (recommendations) => set({ recommendations }),
  setLessonCopilot: (lessonCopilot) => set({ lessonCopilot }),
  setTeacherGuidance: (teacherGuidance) => set({ teacherGuidance }),
  setLoading: (loading) => set({ loading }),
  setError: (error) => set({ error }),

  // Theme actions
  toggleTheme: () => set((state) => {
    const newTheme = state.theme === 'light' ? 'dark' : 'light';
    localStorage.setItem('theme', newTheme);
    return { theme: newTheme };
  }),
  
  setTheme: (theme) => set(() => {
    localStorage.setItem('theme', theme);
    return { theme };
  }),

  // Clear all
  clearSearch: () => set({
    query: '',
    subject: '',
    grade: '',
    goal: '',
    recommendations: [],
    lessonCopilot: null,
    teacherGuidance: null,
    error: null
  }),

  // Set search parameters
  setSearchParams: (query, subject, grade, goal) => set({
    query,
    subject,
    grade,
    goal: goal || ''
  })
}));

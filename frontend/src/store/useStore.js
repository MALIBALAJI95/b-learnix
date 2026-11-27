import { create } from 'zustand';

const VALID_THEMES = ['light', 'dark'];

const readSavedTheme = () => {
  if (typeof window === 'undefined') {
    return 'dark';
  }

  try {
    const savedTheme = window.localStorage.getItem('theme');
    if (VALID_THEMES.includes(savedTheme)) {
      return savedTheme;
    }
  } catch {
    // Ignore storage access errors in restricted browsing contexts.
  }

  if (window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches) {
    return 'light';
  }

  return 'dark';
};

const persistTheme = (theme) => {
  if (typeof window === 'undefined') {
    return;
  }

  try {
    window.localStorage.setItem('theme', theme);
  } catch {
    // Ignore storage access errors in restricted browsing contexts.
  }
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
  theme: readSavedTheme(),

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
  toggleTheme: () =>
    set((state) => {
      const newTheme = state.theme === 'light' ? 'dark' : 'light';
      persistTheme(newTheme);
      return { theme: newTheme };
    }),

  setTheme: (theme) =>
    set(() => {
      const safeTheme = VALID_THEMES.includes(theme) ? theme : 'dark';
      persistTheme(safeTheme);
      return { theme: safeTheme };
    }),

  // Clear all
  clearSearch: () =>
    set({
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
  setSearchParams: (query, subject, grade, goal) =>
    set({
      query,
      subject,
      grade,
      goal: goal || ''
    })
}));

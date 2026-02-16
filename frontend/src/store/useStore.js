import { create } from 'zustand';

export const useStore = create((set) => ({
  // Search state
  query: '',
  subject: '',
  grade: '',
  
  // Results state
  recommendations: [],
  loading: false,
  error: null,

  // Actions
  setQuery: (query) => set({ query }),
  setSubject: (subject) => set({ subject }),
  setGrade: (grade) => set({ grade }),
  
  setRecommendations: (recommendations) => set({ recommendations }),
  setLoading: (loading) => set({ loading }),
  setError: (error) => set({ error }),

  // Clear all
  clearSearch: () => set({
    query: '',
    subject: '',
    grade: '',
    recommendations: [],
    error: null
  }),

  // Set search parameters
  setSearchParams: (query, subject, grade) => set({
    query,
    subject,
    grade
  })
}));

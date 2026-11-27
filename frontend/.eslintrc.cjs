module.exports = {
  root: true,
  env: {
    browser: true,
    es2021: true
  },
  extends: ['eslint:recommended'],
  parserOptions: {
    ecmaVersion: 'latest',
    sourceType: 'module',
    ecmaFeatures: {
      jsx: true
    }
  },
  rules: {
    // JSX component tags are not tracked by core ESLint without eslint-plugin-react.
    'no-unused-vars': ['warn', { varsIgnorePattern: '^(React|[A-Z])', argsIgnorePattern: '^_' }]
  }
};

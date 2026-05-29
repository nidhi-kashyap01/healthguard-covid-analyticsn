/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        dark: {
          900: '#0a0e27',
          800: '#111827',
          700: '#1f2937',
          600: '#374151',
        },
        neon: {
          blue: '#00d4ff',
          purple: '#a855f7',
          green: '#10b981',
          red: '#ef4444',
          pink: '#ec4899',
        }
      },
      backdropBlur: {
        xs: '2px',
      }
    },
  },
  plugins: [],
}

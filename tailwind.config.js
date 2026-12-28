module.exports = {
  content: ['./**/*.html', './js/**/*.js', '!./node_modules/**'],
  theme: {
    extend: {
      colors: {
        forest: { DEFAULT: '#14301F', deep: '#0C2015', soft: '#2A4A35' },
        ivory: { DEFAULT: '#F4EFE3', light: '#FBF8F1', dark: '#EAE2D0' },
        ink: { DEFAULT: '#1A1B17', soft: '#45453B' },
        clay: { DEFAULT: '#9E3D1B', light: '#E29B6B' },
        ochre: '#D3A15C',
        sand: '#CFC2A6'
      },
      fontFamily: {
        display: ['Fraunces', 'Georgia', 'serif'],
        sans: ['"Instrument Sans"', 'system-ui', 'sans-serif']
      },
      maxWidth: { site: '82rem' }
    }
  }
};

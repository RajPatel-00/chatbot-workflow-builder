module.exports = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      backgroundImage: {
        'gradient-purple': 'linear-gradient(135deg, #9333ea, #ec4899)',
        'gradient-blue': 'linear-gradient(135deg, #2563eb, #0ea5e9)',
        'gradient-green': 'linear-gradient(135deg, #10b981, #06b6d4)',
      },
    },
  },
  plugins: [],
};

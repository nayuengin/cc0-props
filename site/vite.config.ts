import { defineConfig } from 'vite';

export default defineConfig({
  base: '/cc0-props/',
  build: {
    outDir: 'dist',
    target: 'esnext',
    sourcemap: false,
    rollupOptions: {
      output: {
        manualChunks: {
          three: ['three'],
        },
      },
    },
  },
});

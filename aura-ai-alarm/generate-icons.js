import sharp from 'sharp';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

async function generateIcons() {
  // Create a simple SVG icon
  const svgIcon = `
    <svg width="512" height="512" viewBox="0 0 512 512" fill="none" xmlns="http://www.w3.org/2000/svg">
      <rect width="512" height="512" rx="128" fill="#1e1b4b"/>
      <circle cx="256" cy="256" r="160" fill="#8b5cf6" opacity="0.8"/>
      <circle cx="256" cy="256" r="120" fill="#7c3aed"/>
      <path d="M256 160 L256 256 L320 256" stroke="white" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
      <circle cx="256" cy="256" r="8" fill="white"/>
      <text x="256" y="380" text-anchor="middle" fill="white" font-family="Arial, sans-serif" font-size="48" font-weight="bold">AURA</text>
    </svg>
  `;

  // Generate PNG icons
  const svgBuffer = Buffer.from(svgIcon);

  await sharp(svgBuffer)
    .resize(192, 192)
    .png()
    .toFile(path.join(__dirname, 'public', 'pwa-192x192.png'));

  await sharp(svgBuffer)
    .resize(512, 512)
    .png()
    .toFile(path.join(__dirname, 'public', 'pwa-512x512.png'));

  console.log('✅ PWA icons generated successfully!');
}

generateIcons().catch(console.error);
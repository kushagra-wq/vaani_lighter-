# Project Vaani Lite

Vaani Lite is the official modernized, high-performance landing interface for **Project Vaani**—one of the largest open-source speech datasets of Indian languages, capturing the linguistic diversity of India.

## 🚀 Overview

This repository houses the frontend web interface designed to showcase Project Vaani's monumental scale. Built for the web with an enterprise-ready, premium light theme, Vaani Lite highlights the vast dataset size, visual documentation, and demographic distribution of audio files collected from across the Indian subcontinent.

### ✨ Key Features
- **Modern Premium Interface**: A high-fidelity, high-contrast light theme with rich typography, glassmorphism, and complex visual layer rendering (smoky canvas waves, floating text).
- **Interactive Data Mapping**: An integrated Indian interactive map enabling users to explore language distribution directly down to the district level.
- **Dynamic Stats Board**: A symmetrical 10-box layout reflecting the exact real-time numbers of the Vaani corpus (31,255+ hours, 1.5L+ speakers, 109 languages).
- **High Performance**: Transitioned from legacy components to a streamlined Next.js architecture, focusing heavily on reducing load times and prioritizing smooth 60fps animations.

## 🛠 Tech Stack

- **Framework**: [Next.js](https://nextjs.org/) (React)
- **Styling**: [Tailwind CSS](https://tailwindcss.com/)
- **Animations**: Custom CSS Keyframes, HTML5 Canvas API, and GSAP
- **Mapping**: Interactive D3 / TopoJSON integration

## 📦 Local Development

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/vaanilite.git
   cd vaanilite
   ```

2. **Install dependencies:**
   Make sure you have Node.js and Yarn installed.
   ```bash
   yarn install
   ```

3. **Run the development server:**
   ```bash
   yarn dev
   ```
   Open [http://localhost:3000](http://localhost:3000) with your browser to see the result.

## 🗂 Project Structure

The codebase is organized modularly to be highly readable and extensible:

- `/components`: The core UI building blocks of the application.
  - `Hero.jsx`: The premium entry banner with custom smoky wave canvas animations.
  - `Stats.jsx`: The 10-grid numeric dashboard of dataset milestones.
  - `HomepageDataAndMaps.js`: The interactive Indian SVG map explorer.
  - `Header.jsx` & `Footer.jsx`: The primary navigation and global information sections.
- `/pages`: Next.js file-based routing. `index.js` serves as the primary assembly point.
- `/public`: Static assets, images, and TopoJSON map data.
- `/styles`: Global stylesheets, including custom Tailwind configurations and keyframe definitions.

## 🤝 Community & Feedback
Project Vaani is an open initiative. If you notice an issue with the dataset display or want to contribute to the visual interface, you can submit feedback through the integrated Google Form links located in the platform's header and footer.

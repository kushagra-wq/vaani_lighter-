import { useState, useEffect, useRef } from 'react';
import Link from 'next/link';
import Image from 'next/image';
import { useHeroAnimation, useScrollIndicator } from './gsap-provider';
import IIScLogo from '../assets/IIScLogo.png';
import ArtparkLogo from '../assets/ARTPARK.png';
import GoogleLogo from '../assets/GoogleLogo.png';
import BhasniLogo from '../assets/bhashini.png';

/* ─── Premium animated voice waveform ─── */
function HeroWaveform() {
  const canvasRef = useRef(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    let animId;
    let time = 0;

    const resize = () => {
      const dpr = window.devicePixelRatio || 1;
      const rect = canvas.parentElement.getBoundingClientRect();
      canvas.width = rect.width * dpr;
      canvas.height = rect.height * dpr;
      canvas.style.width = rect.width + 'px';
      canvas.style.height = rect.height + 'px';
      ctx.scale(dpr, dpr);
    };

    resize();
    window.addEventListener('resize', resize);

    /* Wave layer definitions — Smoky Premium Theme for Light Background */
    const layers = [
      { freq: 0.003, amp: 65, speed: 0.008, color: 'rgba(66, 133, 244, 0.25)', width: 4.0 },  // Blue Core
      { freq: 0.004, amp: 45, speed: 0.012, color: 'rgba(15, 23, 42, 0.15)', width: 6.0 },  // Slate Accent
      { freq: 0.002, amp: 85, speed: 0.006, color: 'rgba(66, 133, 244, 0.15)', width: 8.0 },  // Wide Blue
      { freq: 0.006, amp: 30, speed: 0.015, color: 'rgba(100, 116, 139, 0.1)', width: 3.0 },  // Silver
      { freq: 0.005, amp: 55, speed: 0.010, color: 'rgba(25, 103, 210, 0.2)', width: 5.0 },   // Deep Blue
    ];

    const draw = () => {
      const W = canvas.clientWidth;
      const H = canvas.clientHeight;
      const centerY = H * 0.48; // slightly above center

      ctx.clearRect(0, 0, W, H);

      layers.forEach((layer) => {
        ctx.beginPath();
        ctx.strokeStyle = layer.color;
        ctx.lineWidth = layer.width;
        ctx.lineJoin = 'round';
        ctx.lineCap = 'round';

        for (let x = 0; x <= W; x += 2) {
          /* Amplitude envelope – bell curve that peaks in the center,
             creating an audio-waveform silhouette */
          const normalX = (x / W - 0.5) * 2; // -1 to 1
          const envelope = Math.exp(-normalX * normalX * 2.5);

          /* Gentle breathing pulse */
          const breathe = 1 + 0.15 * Math.sin(time * 0.6 + layer.freq * 100);

          /* Composite multi-harmonic wave for organic feel */
          const y = centerY +
            layer.amp * envelope * breathe * (
              0.6 * Math.sin(x * layer.freq + time * layer.speed * 60) +
              0.25 * Math.sin(x * layer.freq * 2.1 + time * layer.speed * 90 + 1) +
              0.15 * Math.sin(x * layer.freq * 3.3 + time * layer.speed * 40 + 2.5)
            );

          if (x === 0) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        }

        ctx.stroke();
      });

      /* Subtle glow layer — re-draw the primary wave with a blur for radiance */
      ctx.save();
      ctx.filter = 'blur(16px)';
      ctx.globalAlpha = 0.6;
      ctx.beginPath();
      ctx.strokeStyle = 'rgba(66, 133, 244, 0.4)';
      ctx.lineWidth = 4;
      const primary = layers[0];
      for (let x = 0; x <= W; x += 3) {
        const normalX = (x / W - 0.5) * 2;
        const envelope = Math.exp(-normalX * normalX * 2.5);
        const breathe = 1 + 0.15 * Math.sin(time * 0.6 + primary.freq * 100);
        const y = centerY +
          primary.amp * envelope * breathe * (
            0.6 * Math.sin(x * primary.freq + time * primary.speed * 60) +
            0.25 * Math.sin(x * primary.freq * 2.1 + time * primary.speed * 90 + 1)
          );
        if (x === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
      ctx.restore();

      time += 0.016; // ~60fps timestep
      animId = requestAnimationFrame(draw);
    };

    draw();

    return () => {
      cancelAnimationFrame(animId);
      window.removeEventListener('resize', resize);
    };
  }, []);

  return (
    <div className="absolute inset-0 pointer-events-none overflow-hidden" aria-hidden="true">
      <canvas
        ref={canvasRef}
        className="absolute inset-0 w-full h-full"
        style={{ opacity: 0.9 }}
      />
    </div>
  );
}

/* ─── Floating Indic Script Characters ─── */
const INDIC_CHARS = [
  // Hindi / Devanagari
  'अ', 'आ', 'इ', 'उ', 'ए', 'ओ', 'क', 'ख', 'ग', 'च', 'ज', 'ट', 'ड', 'त', 'द', 'न', 'प', 'ब', 'म', 'र', 'ल', 'व', 'श', 'स', 'ह',
  // Tamil
  'அ', 'ஆ', 'இ', 'உ', 'எ', 'ஒ', 'க', 'ச', 'ட', 'த', 'ந', 'ப', 'ம',
  // Telugu
  'అ', 'ఆ', 'ఇ', 'ఉ', 'ఎ', 'క', 'గ', 'చ', 'ట', 'త', 'న', 'ప', 'మ',
  // Kannada
  'ಅ', 'ಆ', 'ಇ', 'ಉ', 'ಎ', 'ಕ', 'ಗ', 'ಚ', 'ಟ', 'ನ', 'ಪ', 'ಮ',
  // Bengali
  'অ', 'আ', 'ই', 'উ', 'এ', 'ক', 'খ', 'গ', 'চ', 'ট', 'ত', 'দ', 'ন', 'প', 'ব', 'ম',
  // Gujarati
  'અ', 'આ', 'ઇ', 'ઉ', 'એ', 'ક', 'ગ', 'ચ', 'ટ', 'ત', 'ન', 'પ', 'મ',
  // Malayalam
  'അ', 'ஆ', 'ഇ', 'ഉ', 'എ', 'ക', 'ച', 'ട', 'ത', 'ന', 'പ', 'മ',
  // Odia
  'ଅ', 'ଆ', 'ଇ', 'ଉ', 'ଏ', 'କ', 'ଗ', 'ଚ', 'ଟ', 'ତ', 'ନ', 'ପ', 'ମ',
];

function HeroParticles() {
  const [items, setItems] = useState([]);

  useEffect(() => {
    const COLORS = ['#4285F4', '#0F172A', '#64748B', '#1967D2', '#334155'];
    setItems(
      Array.from({ length: 40 }, (_, i) => ({
        char: INDIC_CHARS[Math.floor(Math.random() * INDIC_CHARS.length)],
        left: `${5 + Math.random() * 90}%`,
        delay: `${Math.random() * 10}s`,
        duration: `${15 + Math.random() * 20}s`,
        fontSize: `${12 + Math.random() * 16}px`,
        opacity: 0.05 + Math.random() * 0.10,
        color: COLORS[i % 5],
      }))
    );
  }, []);

  return (
    <div className="absolute inset-0 pointer-events-none overflow-hidden" aria-hidden="true">
      {items.map((p, i) => (
        <span
          key={i}
          className="indic-float"
          style={{
            position: 'absolute',
            left: p.left,
            bottom: '-40px',
            fontSize: p.fontSize,
            fontFamily: "'Noto Sans Devanagari', 'Noto Sans Tamil', 'Noto Sans Telugu', 'Noto Sans Bengali', 'Noto Sans Kannada', sans-serif",
            fontWeight: 700,
            color: p.color,
            animationDelay: p.delay,
            animationDuration: p.duration,
            animationName: 'floatUp',
            animationTimingFunction: 'linear',
            animationIterationCount: 'infinite',
            opacity: 0,
            '--target-opacity': p.opacity,
            userSelect: 'none',
          }}
        >
          {p.char}
        </span>
      ))}
      <style jsx>{`
        @keyframes floatUp {
          0% { transform: translateY(20px); opacity: 0; }
          10% { opacity: var(--target-opacity); }
          40% { opacity: var(--target-opacity); }
          60% { opacity: 0; }
          100% { transform: translateY(-15vh); opacity: 0; }
        }
      `}</style>
    </div>
  );
}

/* ─── Small inline waveform ─── */
function SmallWaveform() {
  return (
    <div className="flex items-end gap-[3px] h-5" aria-hidden="true">
      {[0.6, 1, 0.4, 0.8, 0.5, 1, 0.3, 0.7, 0.9, 0.4, 0.6, 0.8].map((h, i) => (
        <div
          key={i}
          className="w-[2px] rounded-full bg-[#42A5F5]/60 soundwave-bar"
          style={{
            height: `${h * 100}%`,
            animationDelay: `${i * 0.12}s`,
            animationDuration: `${0.8 + Math.random() * 0.8}s`,
          }}
        />
      ))}
    </div>
  );
}

export function Hero() {
  const [isIdle, setIsIdle] = useState(false);
  const timerRef = useRef(null);
  const headlineRef = useRef(null);

  // Hero page load animation
  useHeroAnimation();

  // Scroll indicator fade
  useScrollIndicator();

  useEffect(() => {
    const resetIdle = () => {
      setIsIdle(false);
      if (timerRef.current) clearTimeout(timerRef.current);
      timerRef.current = setTimeout(() => setIsIdle(true), 3000);
    };
    document.addEventListener('mousemove', resetIdle);
    timerRef.current = setTimeout(() => setIsIdle(true), 3000);
    return () => {
      document.removeEventListener('mousemove', resetIdle);
      if (timerRef.current) clearTimeout(timerRef.current);
    };
  }, []);

  // Prepare headline for word-by-word animation
  useEffect(() => {
    if (headlineRef.current) {
      const text = headlineRef.current.textContent;
      const words = text.split(' ');
      headlineRef.current.innerHTML = words
        .map(
          (word) =>
            `<span style="display:inline-block;overflow:hidden;margin-right:0.25em;"><span style="display:inline-block;transform:translateY(110%)" class="hero-headline-word">${word}</span></span>`
        )
        .join(' ');
    }
  }, []);

  return (
    <section
      id="Home"
      className="min-h-screen flex flex-col items-center justify-center pt-28 pb-16 px-4 text-center"
      style={{ background: 'var(--bg-hero)' }}
    >
      {/* Background layers */}
      <HeroWaveform />
      <HeroParticles />

      {/* Radial gradient overlays */}
      <div className="absolute inset-0 pointer-events-none" aria-hidden="true">
        <div
          className="absolute top-0 left-1/2 -translate-x-1/2 w-[1000px] h-[600px] rounded-full"
          style={{ background: 'radial-gradient(ellipse, rgba(66, 165, 245, 0.08) 0%, transparent 70%)' }}
        />
        <div
          className="absolute bottom-0 left-1/4 w-[600px] h-[400px] rounded-full"
          style={{ background: 'radial-gradient(ellipse, rgba(128, 210, 255, 0.05) 0%, transparent 70%)' }}
        />
      </div>

      {/* Content */}
      <div className="flex flex-col items-center gap-12 max-w-5xl mx-auto relative z-10 w-full">
        
        <div className="text-center">
          <span className="font-mono text-[10px] sm:text-xs tracking-[0.4em] text-[#64748B] uppercase font-bold mb-6 block">
            Empowering India's
          </span>
          <h1 className="font-sans text-7xl sm:text-8xl md:text-9xl lg:text-[130px] font-black text-[#4285F4] tracking-tighter leading-[0.85]">
            Linguistic<br />
            Sovereignty.
          </h1>
        </div>

        {/* Quote paragraph */}
        <div className="mt-8 relative max-w-4xl px-4">
          <p className="text-lg sm:text-2xl text-[#334155] italic font-medium leading-relaxed">
            "Project Vaani is one of the largest datasets of Indian dialects ever to exist. Upon completion, it will contain more than 150,000 hours of audio across all districts in India."
          </p>
        </div>

        {/* Supporter logos */}
        <div className="mt-12 w-full max-w-3xl mx-auto relative z-10">
          <div className="flex flex-wrap items-center justify-center gap-10">
            <Link href="https://www.iisc.ac.in/" target="_blank" className="opacity-70 hover:opacity-100 transition-all duration-300 hover:scale-110 transform">
              <span className="inline-flex p-1">
                <Image src={IIScLogo} alt="IISc" width={44} height={44} className="object-contain h-11 w-auto grayscale hover:grayscale-0" />
              </span>
            </Link>
            <Link href="https://artpark.in/" target="_blank" className="opacity-70 hover:opacity-100 transition-all duration-300 hover:scale-110 transform">
              <Image src={ArtparkLogo} alt="Artpark" width={150} height={40} className="object-contain h-10 w-auto grayscale hover:grayscale-0" />
            </Link>
            <Link href="https://cloud.google.com/" target="_blank" className="opacity-70 hover:opacity-100 transition-all duration-300 hover:scale-110 transform">
              <Image src={GoogleLogo} alt="Google" width={100} height={34} className="object-contain h-9 w-auto grayscale hover:grayscale-0" />
            </Link>
            <Link href="https://bhashini.gov.in/" target="_blank" className="opacity-70 hover:opacity-100 transition-all duration-300 hover:scale-110 transform">
              <Image src={BhasniLogo} alt="Bhashini" width={68} height={54} className="object-contain h-12 w-auto grayscale hover:grayscale-0" />
            </Link>
          </div>
        </div>

        {/* CTA buttons */}
        <div className="flex flex-wrap items-center justify-center gap-4 mt-8">
          <Link
            href="#Data"
            className="text-sm font-bold text-white bg-[#4285F4] hover:bg-[#1967D2] px-8 py-3.5 rounded-full transition-colors shadow-lg shadow-[#4285F4]/30"
          >
            Explore the Data
          </Link>
          <Link
            href="https://huggingface.co/datasets/ARTPARK-IISc/VAANI"
            target="_blank"
            className="text-sm font-bold text-[#4285F4] border border-[#4285F4] hover:bg-[#4285F4] hover:text-white px-8 py-3.5 rounded-full transition-colors"
          >
            Download Dataset
          </Link>
        </div>
      </div>

    </section>
  );
}
